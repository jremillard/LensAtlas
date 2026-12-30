"""Wide-angle lens, 5 elements, 2.21 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.099087, -0.075992, 0.047, -0.020533, 0.0056172, -0.00084995, 5.3751e-05),
    2: (0.0, 0.16465, -0.12285, 0.17774, -0.17747, 0.11239, -0.035806, 0.0045041),
    4: (0.0, -0.0069844, -0.027964, 0.039514, -0.029646, 0.0081222, 0.00024475, -0.00031358),
    5: (0.0, 0.0013885, -0.0029923, -6.6168e-05, -0.00011022, -0.00064042, 0.00028798, -4.341e-05),
    6: (0.0, 0.013711, 0.0048909, -0.0017996, -7.6668e-06, -7.0625e-06, 9.1261e-06, -7.9786e-07),
    7: (0.0, 0.013653, -0.016733, 0.014097, -0.0051898, 0.000928, -8.4005e-05, 3.1848e-06),
    8: (0.0, 0.064216, -0.048051, 0.020303, -0.0057661, 0.0010104, -8.54e-05, 1.8279e-06),
    9: (0.0, 0.067849, -0.10331, 0.063245, -0.023736, 0.0054211, -0.00066174, 3.3489e-05),
    10: (0.0, 0.0040099, -0.092323, 0.061038, -0.031791, 0.010151, -0.0016932, 0.0001104),
    11: (0.0, 0.046468, -0.050418, 0.015252, -0.0035908, 0.00077023, -0.00011027, 6.628e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.2893, 0.5, 1.53),  # 1
    (2.0687, 0.8757, None),
    (0.0, 0.1291, None),
    (8.5809, 1.2142, 1.62),
    (-2.5282, 0.578, None),  # 5
    (-9.5377, 1.1267, 1.53),
    (-3.0653, 0.2385, None),
    (-20.231, 0.4738, 1.62),
    (236.7184, 0.1319, None),
    (2.061, 1.0429, 1.53),  # 10
    (3.9009, 0.331, None),
    (0.0, 0.21, 1.52),
    (0.0, 1.1482, None),  # 13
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
