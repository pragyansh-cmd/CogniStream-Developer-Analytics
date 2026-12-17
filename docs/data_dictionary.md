# CogniStream – Data Dictionary

## 1. Introduction
This document describes the proposed data fields for the CogniStream analytics project.

## 2. Data Fields

| Field Name | Description | Data Type |
|---|---|---|
| Developer_ID | Unique developer identifier | String |
| Work_Date | Date of work activity | Date |
| Work_Duration | Total working duration | Numeric |
| Break_Duration | Total break duration | Numeric |
| Task_Count | Number of completed tasks | Integer |
| Focus_Session | Duration of focused work sessions | Numeric |
| Distraction_Count | Number of reported distractions | Integer |
| Workload_Level | Self-reported workload level | String |
| Productivity_Score | Calculated productivity indicator | Numeric |

## 3. Data Validation
- Check missing values.
- Identify duplicate records.
- Validate data types.
- Check inconsistent entries.
- Verify numeric ranges.

## 4. Data Preparation
The data will be organized and cleaned using Python and Pandas before analysis.

## 5. Project Status
Initial data dictionary documentation completed.

## Developer
Pragyansh Gaur
