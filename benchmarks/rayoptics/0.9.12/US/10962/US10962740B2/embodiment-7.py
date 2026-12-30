"""Miniature camera lens, 7 elements, 4.35 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.8207, -0.0062128, 0.0023447, -0.010462, 0.012622, -0.0098136, 0.0040115, -0.00076001, 0.0),
    2: (29.2149, -0.015331, -0.012441, 0.037026, -0.039063, 0.022549, -0.0073433, 0.0010511, 0.0),
    3: (-95.3986, -0.026574, -0.030335, 0.067133, -0.054981, 0.024111, -0.0053036, 0.00045379, 0.0),
    4: (1.306, -0.044662, -0.013964, 0.029057, -0.013579, -0.0057875, 0.0083672, -0.0025156, 0.0),
    5: (-42.8971, 0.034205, -0.040376, 0.0020671, 0.020501, -0.023755, 0.012211, -0.0022302, 0.0),
    6: (-99.0, -0.026385, -0.014164, 0.017244, -0.035204, 0.034914, -0.01693, 0.0033973, 0.0),
    7: (2.7794, 0.03744, -0.055057, 0.044554, -0.0178, 0.0035789, -0.00035116, 1.3441e-05, 0.0),
    8: (1.8208, 0.011675, -0.0064514, -0.0051513, 0.014573, -0.010912, 0.003657, -0.00045966, 0.0),
    9: (-64.0128, -0.04678, 0.043273, -0.048787, 0.033877, -0.015265, 0.0038058, -0.00038225, 0.0),
    10: (98.9985, -0.059977, 0.016432, -0.0061383, -0.00040595, 0.0011836, -0.00046417, 6.0206e-05, 0.0),
    11: (-12.3526, -0.01457, -0.0047167, 0.0016096, -0.00088451, 0.00028038, -3.8429e-05, 1.8841e-06, 0.0),
    12: (-7.1635, 0.0070193, -0.0096023, 0.0014221, -9.2661e-05, 3.061e-06, -5.011e-08, 3.2369e-10, 0.0),
    13: (-0.5267, -0.014637, 0.0036981, -0.0001628, 3.445e-06, -4.0365e-08, 2.677e-10, -9.4225e-13, 1.3719e-15),
    14: (-34.2602, -0.011989, 0.0023946, -0.00027315, 1.315e-05, -3.4167e-07, 4.856e-09, -3.5317e-11, 1.0285e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1811, 0.7528, 1.55),  # 1
    (16.691, 0.0615, None),
    (7.5044, 0.25, 1.76),
    (3.0566, 0.1548, None),
    (5.1691, 0.4189, 1.55),  # 5
    (-80.8079, 0.355, None),
    (-2.6798, 0.25, 1.76),
    (-5.5109, 0.03, None),
    (7.5431, 0.6563, 1.69),
    (-17.9339, 0.5525, None),  # 10
    (4.4568, 0.7502, 1.53),
    (-6.9182, 0.959, None),
    (-1.9013, 0.32, 1.54),
    (6.0193, 0.1762, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.0603, None),
    (0.0, -0.027003, None),  # 17
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
