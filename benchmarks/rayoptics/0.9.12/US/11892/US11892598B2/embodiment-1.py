"""Miniature camera lens, 5 elements, 3.218 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.8418, 0.41006, -3.3243, 39.466, -298.12, 1395.8, -4077.1, 7227.9, -7111.5, 2977.0),
    2: (20.132, 0.075397, -2.8895, 33.763, -246.19, 1119.3, -3209.0, 5625.7, -5509.5, 2311.0),
    3: (33.79, -0.15917, 0.63928, -8.0837, 57.706, -275.47, 826.93, -1499.7, 1488.7, -614.38),
    4: (-2.949, -0.17914, 0.54835, -5.8453, 35.22, -135.32, 326.15, -473.16, 373.72, -121.94),
    5: (-3.1467, -0.28672, 0.74214, -7.3685, 42.417, -144.41, 307.04, -398.76, 287.15, -87.208),
    6: (-3.6045, 0.0039367, -0.52803, 1.4196, -2.4232, 2.9758, -2.3243, 1.0105, -0.18792, 0.0021046),
    7: (22.424, 0.26919, -0.4562, 0.45445, -0.32819, 0.11191, 0.017183, -0.02837, 0.0088577, -0.00093162),
    8: (-7.0277, 0.39027, -0.27295, 0.087663, -0.030701, 0.020946, -0.010508, 0.0028498, -0.00039131, 2.1559e-05),
    9: (2.1938, -0.080399, -0.074089, 0.12141, -0.072904, 0.024175, -0.0047858, 0.00056392, -3.6563e-05, 1.0055e-06),
    10: (-5.057, -0.12927, 0.080314, -0.042474, 0.015731, -0.0038246, 0.00059948, -5.903e-05, 3.3606e-06, -8.4893e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.49, 0.455, 1.5444),  # 1
    (5.172, 0.267, None),
    (-9.789, 0.429, 1.5444),
    (-2.298, 0.178, None),
    (-1.243, 0.469, 1.67),  # 5
    (-2.371, 0.269, None),
    (10.839, 0.609, 1.5444),
    (-1.258, 0.136, None),
    (7.117, 0.426, 1.5346),
    (0.806, 0.498, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.383, None),  # 12
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
print(json.dumps(out))
