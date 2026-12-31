
#==============================================================================
def waterlevel (field):

    description = ''
    if 'rmse' in field:
        description = 'Root Mean Square Error, meters.'
    elif 'bias' in field:
        description = 'Model Bias, meters.'
    elif 'peak' in field:
        description = 'Model Peak, meters.'
    elif 'plag' in field:
        description = 'Model Peak Lag, minutes.'
    elif 'cc' in field:
        description = 'Pearson correlation coefficient, unitless.'
    elif 'wia' in field:
        description = 'Willmott Index of Agreement, unitless.'
    elif 'pbrnse' in field:
        description = 'Positive part of the bias-removed Nash-Sutcliffe efficiency, unitless.'
    elif 'npts' in field:
        description = 'Number of points in the analysis.'
    return description