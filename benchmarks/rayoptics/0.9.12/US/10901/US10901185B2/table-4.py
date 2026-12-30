"""Miniature camera lens, 6 elements, 1.2 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.059  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (80.5955, -0.12162, 0.18849, -1.5211, 7.5199, -22.215, 40.669, -43.886, 25.016, -5.3709),
    4: (-76.1056, -0.34969, 0.54336, -3.2627, 62.363, -609.0, 3267.1, -9939.5, 16140.0, -10884.0),
    6: (-0.7406, -0.20378, 0.032852, 1.0041, -6.4533, 20.05, -20.39, -38.759, 116.67, -77.554),
    7: (-0.0324, 1.1024, -15.869, 117.87, -581.69, 1983.9, -4582.6, 6821.2, -5903.6, 2267.6),
    8: (3.0038, 1.2959, -21.182, 161.81, -828.67, 2973.3, -7278.2, 11485.0, -10493.0, 4214.0),
    9: (-1.8769, 0.48189, -9.862, 77.021, -366.49, 1138.0, -2303.4, 2920.7, -2102.8, 654.68),
    10: (-0.4481, -0.0019894, -2.77, 25.87, -120.59, 333.79, -564.23, 563.4, -296.58, 58.853),
    11: (23.5167, -0.19917, 0.68777, 0.65421, -8.166, 29.627, -67.88, 99.202, -80.247, 26.532),
    12: (1.6705, -0.46199, 0.37327, -0.2028, -1.5536, 5.0672, -9.0639, 9.4133, -5.0115, 0.86763),
    13: (0.2458, -0.19763, -0.28461, 1.3506, -3.4902, 5.841, -6.5492, 4.735, -1.9827, 0.36236),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.5914, 0.7971, 1.59),  # 1
    (0.8581, 0.7026, None),
    (-7.766, 1.0, 1.67),
    (-4.1619, 0.1568, None),
    (0.0, 0.1631, None),  # 5
    (1.2223, 0.5373, 1.55),
    (-1.376, 0.054, None),
    (-3.5286, 0.22, 1.65),
    (1.2403, 0.0476, None),
    (1.6068, 0.479, 1.55),  # 10
    (-4.5894, 0.1609, None),
    (1.6081, 0.455, 1.54),
    (1.5846, 0.2035, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.913, None),  # 15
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
