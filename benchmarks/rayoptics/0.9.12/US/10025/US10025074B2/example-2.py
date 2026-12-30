"""Miniature camera lens, 6 elements, 4.078 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.1862, 0.0, -0.00447104, 0.0, 0.0039693, 0.0, -0.0242993, 0.0, 0.012288, 0.0, -0.000140306, 0.0, -0.0099283, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (10.0, 0.0, -0.036786, 0.0, 0.0170733, 0.0, 0.00118524, 0.0, -0.0310544, 0.0, 0.0121655, 0.0, -0.0059624, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-10.0, 0.0, -0.0264303, 0.0, 0.0622339, 0.0, -0.0317679, 0.0, 0.0939899, 0.0, -0.141545, 0.0, 0.101735, 0.0, -0.0290403, 0.0, 0.0, 0.0, 0.0),
    6: (-20.0, 0.0, 0.06336, 0.0, 0.121291, 0.0, -0.650193, 0.0, 1.87261, 0.0, -2.73398, 0.0, 2.05419, 0.0, -0.613763, 0.0, 0.0, 0.0, 0.0),
    7: (-10.0, 0.0, -0.0247859, 0.0, -0.0422195, 0.0, -9.77448e-05, 0.0, 0.0417555, 0.0, -0.111968, 0.0, 0.0788884, 0.0, -0.00566499, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, 0.0, -0.0690463, 0.0, -0.000366563, 0.0, 0.048631, 0.0, -0.140687, 0.0, 0.0757128, 0.0, 0.00970642, 0.0, -0.0100559, 0.0, 0.0, 0.0, 0.0),
    9: (-10.0, -0.0113719, -0.115355, -0.231897, 0.318747, 0.0568636, -0.1384, -0.07432, 0.0151581, 0.044346, 0.00710352, 0.00112871, 1.06492e-05, -0.0148635, -0.00765909, 0.00928444, 0.0114224, 0.00546667, -0.0108552),
    10: (4.6949, 0.0249178, -0.245427, 0.0681291, 0.0483286, 0.0198696, -0.0223271, -0.00429297, -0.010435, 0.00234532, 0.000490411, 0.00117633, 0.00412482, 0.00143481, -0.000467111, -0.00120397, -0.000879235, -4.14674e-05, 0.000386562),
    11: (9.8225, -0.0331438, 0.0566494, -0.132709, 0.0245388, 0.0296795, 0.00341498, -0.0116784, -0.00241092, 0.0032169, -0.00214622, 0.0016747, -0.00121865, 0.000594192, 0.000237831, -6.8648e-05, -0.000163554, -1.3743e-05, 4.36753e-05),
    12: (-10.0, -0.0895595, 0.00125414, 0.00363944, -0.0278459, 0.00916563, 0.0107219, -0.0013002, -0.00235417, -0.000399661, -4.29781e-05, 0.000348817, 8.09967e-05, -5.35468e-05, -4.42238e-06, 6.25376e-07, 4.81564e-07, -3.47317e-07, -1.77522e-07),
    13: (-0.587987207, -0.0887534, -0.367667, 0.158346, 0.0354229, -0.00521647, -0.0114088, 0.000478819, 0.00129286, 2.43831e-05, -0.000110965, 1.65483e-06, 5.45784e-06, -6.57427e-07, 1.12769e-08, 8.42301e-10, -1.38127e-09, -1.58601e-10, 9.74522e-11),
    14: (-4.154770973, -0.0145184, -0.179081, 0.104474, 0.0265325, -0.0384963, 0.00844647, 0.000223799, 0.000228382, 5.15144e-05, -0.000118969, -2.87487e-06, 1.23073e-05, -3.62891e-07, -3.81498e-07, -5.32011e-09, -5.68845e-11, 4.81453e-10, 2.72376e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.29, None),  # 1
    (0.0, -0.29, None),
    (1.6864, 0.5825, 1.543),
    (7.5554, 0.0353, None),
    (7.4324, 0.217, 1.65),  # 5
    (3.2125, 0.3001, None),
    (5.5, 0.4, 1.543),
    (9.0, 0.1934, None),
    (11.0182, 0.3497, 1.635),
    (5.4753, 0.3734, None),  # 10
    (19.4337, 0.75, 1.534),
    (-2.6309, 0.444, None),
    (2.1983, 0.5, 1.534),
    (1.032, 0.6536, None),
    (0.0, 0.11, 1.514),  # 15
    (0.0, 0.21, None),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
