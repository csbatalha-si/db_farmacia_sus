/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.20-13.1.2-MariaDB, for Linux (x86_64)
--
-- Host: localhost    Database: db_farmacia_sus
-- ------------------------------------------------------
-- Server version	13.1.2-MariaDB

SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT;
SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS;
SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION;
SET NAMES utf8mb4;
SET @OLD_TIME_ZONE=@@TIME_ZONE;
SET TIME_ZONE='+00:00';
SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO';
/*M!100616 SET @OLD_NOTE_VERBOSITY=@@NOTE_VERBOSITY, NOTE_VERBOSITY=0 */;

--
-- Table structure for table `tbl_estoque_lotes`
--

DROP TABLE IF EXISTS `tbl_estoque_lotes`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE TABLE `tbl_estoque_lotes` (
  `id_lote` int(11) NOT NULL AUTO_INCREMENT,
  `id_insumo` int(11) NOT NULL,
  `numero_lote` varchar(30) NOT NULL,
  `data_validade` date NOT NULL,
  `fabricante` varchar(50) DEFAULT NULL,
  `quantidade_atual` int(11) NOT NULL DEFAULT 0,
  PRIMARY KEY (`id_lote`),
  KEY `id_insumo` (`id_insumo`),
  CONSTRAINT `1` FOREIGN KEY (`id_insumo`) REFERENCES `tbl_insumos` (`id_insumo`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `tbl_insumos`
--

DROP TABLE IF EXISTS `tbl_insumos`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE TABLE `tbl_insumos` (
  `id_insumo` int(11) NOT NULL AUTO_INCREMENT,
  `nome_item` varchar(100) NOT NULL,
  `descricao` text DEFAULT NULL,
  `codigo_catmat` varchar(20) NOT NULL,
  `grupo_equivalencia` varchar(50) NOT NULL,
  `genero_alvo` varchar(20) DEFAULT NULL,
  `estoque_minimo` int(11) NOT NULL DEFAULT 0,
  PRIMARY KEY (`id_insumo`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `tbl_laudo_itens`
--

DROP TABLE IF EXISTS `tbl_laudo_itens`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE TABLE `tbl_laudo_itens` (
  `id_laudo_item` int(11) NOT NULL AUTO_INCREMENT,
  `id_laudo` int(11) NOT NULL,
  `id_insumo` int(11) NOT NULL,
  `cota_autorizada` int(11) NOT NULL,
  `frequencia` varchar(20) NOT NULL DEFAULT 'MENSAL',
  PRIMARY KEY (`id_laudo_item`),
  KEY `fk_itens_laudo` (`id_laudo`),
  KEY `fk_itens_insumo` (`id_insumo`),
  CONSTRAINT `fk_itens_insumo` FOREIGN KEY (`id_insumo`) REFERENCES `tbl_insumos` (`id_insumo`),
  CONSTRAINT `fk_itens_laudo` FOREIGN KEY (`id_laudo`) REFERENCES `tbl_laudos_paciente` (`id_laudo`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `tbl_laudos_paciente`
--

DROP TABLE IF EXISTS `tbl_laudos_paciente`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE TABLE `tbl_laudos_paciente` (
  `id_laudo` int(11) NOT NULL AUTO_INCREMENT,
  `id_paciente` int(11) NOT NULL,
  `crm_medico` varchar(15) NOT NULL,
  `data_emissao` date NOT NULL,
  `validade_meses` int(11) NOT NULL DEFAULT 6,
  PRIMARY KEY (`id_laudo`),
  KEY `fk_laudo_paciente` (`id_paciente`),
  CONSTRAINT `fk_laudo_paciente` FOREIGN KEY (`id_paciente`) REFERENCES `tbl_pacientes` (`id_paciente`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `tbl_movimentacao_estoque`
--

DROP TABLE IF EXISTS `tbl_movimentacao_estoque`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE TABLE `tbl_movimentacao_estoque` (
  `id_movimentacao` int(11) NOT NULL AUTO_INCREMENT,
  `id_insumo` int(11) NOT NULL,
  `id_lote` int(11) NOT NULL,
  `id_paciente` int(11) DEFAULT NULL,
  `id_usuario` int(11) NOT NULL,
  `tipo_movimentacao` varchar(30) NOT NULL,
  `observacao` varchar(255) DEFAULT NULL,
  `quantidade` int(11) NOT NULL,
  `data_hora` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id_movimentacao`),
  KEY `id_insumo` (`id_insumo`),
  KEY `id_lote` (`id_lote`),
  KEY `id_paciente` (`id_paciente`),
  KEY `id_usuario` (`id_usuario`),
  CONSTRAINT `1` FOREIGN KEY (`id_insumo`) REFERENCES `tbl_insumos` (`id_insumo`),
  CONSTRAINT `2` FOREIGN KEY (`id_lote`) REFERENCES `tbl_estoque_lotes` (`id_lote`),
  CONSTRAINT `3` FOREIGN KEY (`id_paciente`) REFERENCES `tbl_pacientes` (`id_paciente`),
  CONSTRAINT `4` FOREIGN KEY (`id_usuario`) REFERENCES `tbl_usuarios` (`id_usuario`)
) ENGINE=InnoDB AUTO_INCREMENT=54 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
SET character_set_client = @saved_cs_client;
SET @saved_cs_client      = @@character_set_client;
SET @saved_cs_results     = @@character_set_results;
SET @saved_col_connection = @@collation_connection;
SET character_set_client  = utf8mb4;
SET character_set_results = utf8mb4;
SET collation_connection  = utf8mb4_0900_ai_ci;
SET @saved_sql_mode       = @@sql_mode;
SET sql_mode              = 'STRICT_TRANS_TABLES,ERROR_FOR_DIVISION_BY_ZERO,NO_AUTO_CREATE_USER,NO_ENGINE_SUBSTITUTION';
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` TRIGGER valida_cota_mensal
BEFORE INSERT ON tbl_movimentacao_estoque
FOR EACH ROW
BEGIN
    DECLARE v_cota_autorizada INT DEFAULT NULL;
    DECLARE v_total_retirado_mes INT;
    DECLARE v_insumo_do_lote INT DEFAULT NULL;
    DECLARE v_grupo_entregue VARCHAR(50) DEFAULT NULL;
    DECLARE v_saldo_atual INT DEFAULT 0;

    -- TRAVA 1: Verifica se o lote pertence ao insumo e captura o saldo atual
    SELECT id_insumo, quantidade_atual INTO v_insumo_do_lote, v_saldo_atual
    FROM tbl_estoque_lotes
    WHERE id_lote = NEW.id_lote;

    IF v_insumo_do_lote IS NULL OR v_insumo_do_lote <> NEW.id_insumo THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Operação Cancelada: O lote informado não pertence a este insumo!';
    END IF;

    -- TRAVA 2: Impede saldo negativo em saídas (Dispensação, Perda ou Ajuste Negativo)
    IF NEW.tipo_movimentacao NOT LIKE '%(+)%' AND NEW.tipo_movimentacao NOT LIKE '%Entrada%' THEN
        IF v_saldo_atual < NEW.quantidade THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Operação Cancelada: Saldo insuficiente neste lote para realizar a baixa!';
        END IF;
    END IF;

    -- TRAVA 3 (Apenas para Dispensação ao Paciente): Valida laudo, equivalência e cota
    IF NEW.tipo_movimentacao LIKE 'Dispens%' THEN
        IF NEW.id_paciente IS NULL THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Operação Cancelada: É obrigatório informar o paciente para dispensação!';
        END IF;

        SELECT grupo_equivalencia INTO v_grupo_entregue
        FROM tbl_insumos
        WHERE id_insumo = NEW.id_insumo;

        SELECT li.cota_autorizada INTO v_cota_autorizada
        FROM tbl_laudos_paciente l
        INNER JOIN tbl_laudo_itens li ON l.id_laudo = li.id_laudo
        INNER JOIN tbl_insumos i ON li.id_insumo = i.id_insumo
        WHERE l.id_paciente = NEW.id_paciente
          AND i.grupo_equivalencia = v_grupo_entregue
          AND NOW() BETWEEN l.data_emissao AND DATE_ADD(l.data_emissao, INTERVAL l.validade_meses MONTH)
        ORDER BY l.data_emissao DESC
        LIMIT 1;

        IF v_cota_autorizada IS NULL THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Operação Cancelada: Paciente sem laudo válido ou especificação (gênero/calibre) incompatível!';
        END IF;

        SELECT COALESCE(SUM(m.quantidade), 0) INTO v_total_retirado_mes
        FROM tbl_movimentacao_estoque m
        INNER JOIN tbl_insumos i ON m.id_insumo = i.id_insumo
        WHERE m.id_paciente = NEW.id_paciente
          AND i.grupo_equivalencia = v_grupo_entregue
          AND m.tipo_movimentacao LIKE 'Dispens%'
          AND MONTH(m.data_hora) = MONTH(NOW())
          AND YEAR(m.data_hora) = YEAR(NOW());

        IF (v_total_retirado_mes + NEW.quantidade) > v_cota_autorizada THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Operação Cancelada: O paciente já atingiu ou vai estourar a cota mensal permitida!';
        END IF;
    END IF;
END
;;
DELIMITER ;
SET sql_mode              = @saved_sql_mode;
SET character_set_client  = @saved_cs_client;
SET character_set_results = @saved_cs_results;
SET collation_connection  = @saved_col_connection;
SET @saved_cs_client      = @@character_set_client;
SET @saved_cs_results     = @@character_set_results;
SET @saved_col_connection = @@collation_connection;
SET character_set_client  = utf8mb4;
SET character_set_results = utf8mb4;
SET collation_connection  = utf8mb4_0900_ai_ci;
SET @saved_sql_mode       = @@sql_mode;
SET sql_mode              = 'STRICT_TRANS_TABLES,ERROR_FOR_DIVISION_BY_ZERO,NO_AUTO_CREATE_USER,NO_ENGINE_SUBSTITUTION';
DELIMITER ;;
CREATE DEFINER=`root`@`localhost` TRIGGER baixa_estoque_automatica
AFTER INSERT ON tbl_movimentacao_estoque
FOR EACH ROW
BEGIN
    IF NEW.tipo_movimentacao LIKE '%(+)%' OR NEW.tipo_movimentacao LIKE '%Entrada%' THEN
        UPDATE tbl_estoque_lotes
        SET quantidade_atual = quantidade_atual + NEW.quantidade
        WHERE id_lote = NEW.id_lote;
    ELSE
        UPDATE tbl_estoque_lotes
        SET quantidade_atual = quantidade_atual - NEW.quantidade
        WHERE id_lote = NEW.id_lote;
    END IF;
END
;;
DELIMITER ;
SET sql_mode              = @saved_sql_mode;
SET character_set_client  = @saved_cs_client;
SET character_set_results = @saved_cs_results;
SET collation_connection  = @saved_col_connection;

--
-- Table structure for table `tbl_pacientes`
--

DROP TABLE IF EXISTS `tbl_pacientes`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE TABLE `tbl_pacientes` (
  `id_paciente` int(11) NOT NULL AUTO_INCREMENT,
  `nome_paciente` varchar(150) NOT NULL,
  `municipio` varchar(100) DEFAULT 'Belém',
  `cns` char(15) NOT NULL,
  `cpf` char(11) NOT NULL,
  `data_nascimento` date NOT NULL,
  PRIMARY KEY (`id_paciente`),
  UNIQUE KEY `cns` (`cns`),
  UNIQUE KEY `cpf` (`cpf`)
) ENGINE=InnoDB AUTO_INCREMENT=18 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `tbl_sessoes_usuarios`
--

DROP TABLE IF EXISTS `tbl_sessoes_usuarios`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE TABLE `tbl_sessoes_usuarios` (
  `id_sessao` int(11) NOT NULL AUTO_INCREMENT,
  `id_usuario` int(11) NOT NULL,
  `token_sessao` varchar(255) NOT NULL,
  `ip_computador` varchar(45) DEFAULT NULL,
  `data_login` datetime DEFAULT current_timestamp(),
  `data_expiracao` datetime NOT NULL,
  `status_sessao` varchar(20) DEFAULT 'ATIVA',
  PRIMARY KEY (`id_sessao`),
  UNIQUE KEY `token_sessao` (`token_sessao`),
  KEY `fk_sessao_usuario` (`id_usuario`),
  CONSTRAINT `fk_sessao_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `tbl_usuarios` (`id_usuario`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `tbl_usuarios`
--

DROP TABLE IF EXISTS `tbl_usuarios`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE TABLE `tbl_usuarios` (
  `id_usuario` int(11) NOT NULL AUTO_INCREMENT,
  `nome_usuario` varchar(100) NOT NULL,
  `login` varchar(30) NOT NULL,
  `senha_hash` varchar(255) NOT NULL,
  `perfil_acesso` enum('ATENDENTE','FARMACEUTICO','ADMiNISTRADOR') NOT NULL,
  `ativo` tinyint(1) NOT NULL DEFAULT 1,
  PRIMARY KEY (`id_usuario`),
  UNIQUE KEY `login` (`login`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `v_alerta_vencimento`
--

DROP TABLE IF EXISTS `v_alerta_vencimento`;
DROP VIEW IF EXISTS `v_alerta_vencimento`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE VIEW `v_alerta_vencimento` AS SELECT
 NULL AS `id_insumo`,
 NULL AS `Insumo`,
 NULL AS `Lote`,
 NULL AS `Fabricante`,
 NULL AS `Data de Validade`,
 NULL AS `Dias Restantes`,
 NULL AS `Status Validade`;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `v_alertas_estoque_minimo`
--

DROP TABLE IF EXISTS `v_alertas_estoque_minimo`;
DROP VIEW IF EXISTS `v_alertas_estoque_minimo`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE VIEW `v_alertas_estoque_minimo` AS SELECT
 NULL AS `id_insumo`,
 NULL AS `insumo`,
 NULL AS `estoque minimo exigido`,
 NULL AS `estoque atual total`,
 NULL AS `status abastecimento`;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `v_alertas_vencimento`
--

DROP TABLE IF EXISTS `v_alertas_vencimento`;
DROP VIEW IF EXISTS `v_alertas_vencimento`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE VIEW `v_alertas_vencimento` AS SELECT
 NULL AS `id_insumo`,
 NULL AS `Insumo`,
 NULL AS `Lote`,
 NULL AS `Fabricante`,
 NULL AS `Data de Validade`,
 NULL AS `Dias Restantes`,
 NULL AS `Status Validade`;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `v_aletas_estoque_minimo`
--

DROP TABLE IF EXISTS `v_aletas_estoque_minimo`;
DROP VIEW IF EXISTS `v_aletas_estoque_minimo`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE VIEW `v_aletas_estoque_minimo` AS SELECT
 NULL AS `id_insumo`,
 NULL AS `insumo`,
 NULL AS `estoque minimo exigido`,
 NULL AS `estoque atual total`,
 NULL AS `status abastecimento`;
SET character_set_client = @saved_cs_client;

--
-- Temporary table structure for view `v_auditoria_movimentacoes`
--

DROP TABLE IF EXISTS `v_auditoria_movimentacoes`;
DROP VIEW IF EXISTS `v_auditoria_movimentacoes`;
SET @saved_cs_client     = @@character_set_client;
SET character_set_client = utf8mb4;
CREATE VIEW `v_auditoria_movimentacoes` AS SELECT
 NULL AS `ID`,
 NULL AS `Data/Hora`,
 NULL AS `Responsável`,
 NULL AS `Perfil`,
 NULL AS `Operação`,
 NULL AS `Insumo`,
 NULL AS `Lote`,
 NULL AS `Qtd`,
 NULL AS `Paciente`,
 NULL AS `Justificativa / Observação`;
SET character_set_client = @saved_cs_client;

--
-- Dumping events for database 'db_farmacia_sus'
--

--
-- Dumping routines for database 'db_farmacia_sus'
--

--
-- Final view structure for view `v_alerta_vencimento`
--

DROP VIEW IF EXISTS `v_alerta_vencimento`;
SET @saved_cs_client          = @@character_set_client;
SET @saved_cs_results         = @@character_set_results;
SET @saved_col_connection     = @@collation_connection;
SET character_set_client      = utf8mb4;
SET character_set_results     = utf8mb4;
SET collation_connection      = utf8mb4_0900_ai_ci;
CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `v_alerta_vencimento` AS select `v_alertas_vencimento`.`id_insumo` AS `id_insumo`,`v_alertas_vencimento`.`Insumo` AS `Insumo`,`v_alertas_vencimento`.`Lote` AS `Lote`,`v_alertas_vencimento`.`Fabricante` AS `Fabricante`,`v_alertas_vencimento`.`Data de Validade` AS `Data de Validade`,`v_alertas_vencimento`.`Dias Restantes` AS `Dias Restantes`,`v_alertas_vencimento`.`Status Validade` AS `Status Validade` from `v_alertas_vencimento`;
SET character_set_client      = @saved_cs_client;
SET character_set_results     = @saved_cs_results;
SET collation_connection      = @saved_col_connection;

--
-- Final view structure for view `v_alertas_estoque_minimo`
--

DROP VIEW IF EXISTS `v_alertas_estoque_minimo`;
SET @saved_cs_client          = @@character_set_client;
SET @saved_cs_results         = @@character_set_results;
SET @saved_col_connection     = @@collation_connection;
SET character_set_client      = utf8mb4;
SET character_set_results     = utf8mb4;
SET collation_connection      = utf8mb4_0900_ai_ci;
CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `v_alertas_estoque_minimo` AS select `i`.`id_insumo` AS `id_insumo`,`i`.`nome_item` AS `insumo`,`i`.`estoque_minimo` AS `estoque minimo exigido`,coalesce(sum(`l`.`quantidade_atual`),0) AS `estoque atual total`,case when coalesce(sum(`l`.`quantidade_atual`),0) = 0 then 'zerado!!' when coalesce(sum(`l`.`quantidade_atual`),0) <= `i`.`estoque_minimo` then 'abaixo do minimo' else 'disponivel' end AS `status abastecimento` from (`tbl_insumos` `i` left join `tbl_estoque_lotes` `l` on(`i`.`id_insumo` = `l`.`id_insumo`)) group by `i`.`id_insumo`,`i`.`nome_item`,`i`.`estoque_minimo`;
SET character_set_client      = @saved_cs_client;
SET character_set_results     = @saved_cs_results;
SET collation_connection      = @saved_col_connection;

--
-- Final view structure for view `v_alertas_vencimento`
--

DROP VIEW IF EXISTS `v_alertas_vencimento`;
SET @saved_cs_client          = @@character_set_client;
SET @saved_cs_results         = @@character_set_results;
SET @saved_col_connection     = @@collation_connection;
SET character_set_client      = utf8mb4;
SET character_set_results     = utf8mb4;
SET collation_connection      = utf8mb4_0900_ai_ci;
CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `v_alertas_vencimento` AS select `i`.`id_insumo` AS `id_insumo`,`i`.`nome_item` AS `Insumo`,`l`.`numero_lote` AS `Lote`,`l`.`fabricante` AS `Fabricante`,`l`.`data_validade` AS `Data de Validade`,to_days(`l`.`data_validade`) - to_days(curdate()) AS `Dias Restantes`,case when to_days(`l`.`data_validade`) - to_days(curdate()) < 0 then '❌ VENCIDO' when to_days(`l`.`data_validade`) - to_days(curdate()) <= 60 then '⚠️ CRÍTICO (Menos de 60 dias)' else '✅ Regular' end AS `Status Validade` from (`tbl_estoque_lotes` `l` join `tbl_insumos` `i` on(`l`.`id_insumo` = `i`.`id_insumo`)) where `l`.`quantidade_atual` > 0;
SET character_set_client      = @saved_cs_client;
SET character_set_results     = @saved_cs_results;
SET collation_connection      = @saved_col_connection;

--
-- Final view structure for view `v_aletas_estoque_minimo`
--

DROP VIEW IF EXISTS `v_aletas_estoque_minimo`;
SET @saved_cs_client          = @@character_set_client;
SET @saved_cs_results         = @@character_set_results;
SET @saved_col_connection     = @@collation_connection;
SET character_set_client      = utf8mb4;
SET character_set_results     = utf8mb4;
SET collation_connection      = utf8mb4_0900_ai_ci;
CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `v_aletas_estoque_minimo` AS select `i`.`id_insumo` AS `id_insumo`,`i`.`nome_item` AS `insumo`,`i`.`estoque_minimo` AS `estoque minimo exigido`,coalesce(sum(`l`.`quantidade_atual`),0) AS `estoque atual total`,case when coalesce(sum(`l`.`quantidade_atual`),0) = 0 then 'zerado!!' when coalesce(sum(`l`.`quantidade_atual`),0) <= `i`.`estoque_minimo` then 'abaixo do minimo' else 'disponivel' end AS `status abastecimento` from (`tbl_insumos` `i` left join `tbl_estoque_lotes` `l` on(`i`.`id_insumo` = `l`.`id_insumo`)) group by `i`.`id_insumo`,`i`.`nome_item`,`i`.`estoque_minimo`;
SET character_set_client      = @saved_cs_client;
SET character_set_results     = @saved_cs_results;
SET collation_connection      = @saved_col_connection;

--
-- Final view structure for view `v_auditoria_movimentacoes`
--

DROP VIEW IF EXISTS `v_auditoria_movimentacoes`;
SET @saved_cs_client          = @@character_set_client;
SET @saved_cs_results         = @@character_set_results;
SET @saved_col_connection     = @@collation_connection;
SET character_set_client      = utf8mb4;
SET character_set_results     = utf8mb4;
SET collation_connection      = utf8mb4_0900_ai_ci;
CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `v_auditoria_movimentacoes` AS select `m`.`id_movimentacao` AS `ID`,date_format(`m`.`data_hora`,'%d/%m/%Y %H:%i') AS `Data/Hora`,`u`.`nome_usuario` AS `Responsável`,`u`.`perfil_acesso` AS `Perfil`,`m`.`tipo_movimentacao` AS `Operação`,`i`.`nome_item` AS `Insumo`,`l`.`numero_lote` AS `Lote`,`m`.`quantidade` AS `Qtd`,coalesce(`p`.`nome_paciente`,'— Uso Interno / Estoque —') AS `Paciente`,coalesce(`m`.`observacao`,'Dispensação regular de balcão') AS `Justificativa / Observação` from ((((`tbl_movimentacao_estoque` `m` join `tbl_usuarios` `u` on(`m`.`id_usuario` = `u`.`id_usuario`)) join `tbl_insumos` `i` on(`m`.`id_insumo` = `i`.`id_insumo`)) join `tbl_estoque_lotes` `l` on(`m`.`id_lote` = `l`.`id_lote`)) left join `tbl_pacientes` `p` on(`m`.`id_paciente` = `p`.`id_paciente`)) order by `m`.`data_hora` desc;
SET character_set_client      = @saved_cs_client;
SET character_set_results     = @saved_cs_results;
SET collation_connection      = @saved_col_connection;
SET TIME_ZONE=@OLD_TIME_ZONE;

SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT;
SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS;
SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2026-12-29 17:44:06
