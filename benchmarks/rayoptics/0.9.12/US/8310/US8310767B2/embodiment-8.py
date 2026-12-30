"""Miniature camera lens, 6 elements, 2.98 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-12.5748, 0.3463, -0.914399, 0.791985, -0.366895, -1.21704, 1.14894),
    2: (0.0, -0.382174, 1.01579, -2.29154, 1.87988, -1.34071, 2.13374),
    4: (0.0, -0.294827, 1.91318, -3.3155, -0.969656, 13.2826, -9.63036),
    5: (-34.9889, 0.0618229, 0.0929861, 0.14834, -2.65811, 0.949359, 0.0),
    6: (-57.3913, -0.210456, -0.557438, -0.345765, -0.935451, -4.99355, 0.0),
    7: (-11.2299, -0.286225, -0.0625401, 0.255897, -2.47447, 3.35996, 0.21871),
    8: (0.0, -0.543903, 0.501595, -1.24179, 3.47946, -2.55661, 0.0),
    9: (0.0, -0.413614, 0.599205, -0.8919, 1.20125, -0.638884, 0.0),
    10: (-99.0, -0.320941, 0.893865, -1.28159, 1.22158, -0.576235, 0.0726787),
    11: (-3.3053, -0.384285, 0.430413, -0.428367, 0.503876, -0.188479, 0.0),
    12: (0.0, -0.265504, 0.109656, 0.0293056, -0.0556308, 0.024353, -0.00353819),
    13: (-6.42494, -0.198873, 0.134427, -0.0696573, 0.0226517, -0.00430663, 0.00035625),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5047, 0.391, 1.53),  # 1
    (-19.429014, 0.028, None),
    (0.0, 0.028, None),
    (6.753888, 0.26, 1.632),
    (2.289442, 0.169, None),  # 5
    (2.814621, 0.306, 1.632),
    (3.0921, 0.144, None),
    (-15.082925, 0.26, 1.634),
    (5.558032, 0.075, None),
    (-3.041968, 0.641, 1.53),  # 10
    (-0.590767, 0.051, None),
    (6.666667, 0.45, 1.544),
    (0.684798, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.48, None),  # 15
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
