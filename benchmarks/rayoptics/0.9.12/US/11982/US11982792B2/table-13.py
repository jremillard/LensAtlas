"""Wide-angle lens, 6 elements, 2.72 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (18.3554, -0.16134, 0.84502, -15.314, 156.91, -986.48, 3841.5, -8976.5, 11450.0, -6072.2),
    2: (-38.0739, -0.12494, -0.26966, 3.7621, -33.813, 201.72, -748.49, 1723.2, -2224.1, 1215.2),
    3: (99.0, -0.095179, -0.17656, 0.31764, -3.1809, 37.337, -198.55, 590.98, -895.34, 532.96),
    4: (0.202, 0.098435, -2.1974, 17.93, -89.313, 281.7, -566.19, 702.99, -491.13, 147.53),
    5: (-1.2992, -0.16625, -0.88799, 5.3955, -19.056, 42.072, -58.666, 50.272, -24.175, 4.995),
    6: (-0.1356, -0.22922, -0.32037, 1.5856, -4.1679, 6.8651, -7.1728, 4.5934, -1.6437, 0.25018),
    7: (-0.1162, -0.034663, -0.087286, -0.095073, 1.8235, -4.3178, 5.1408, -3.4696, 1.2636, -0.19357),
    8: (-1.0, -0.33961, 0.33671, 0.26472, -1.55, 2.3944, -1.9466, 0.88769, -0.20339, 0.015947),
    9: (-99.0, -0.32846, 0.25719, 1.3181, -4.2019, 5.8355, -4.6107, 2.1584, -0.56257, 0.063227),
    10: (-1.0, 0.5819, -1.6353, 4.026, -7.2531, 9.4549, -8.7246, 5.4915, -2.1452, 0.35493),
    11: (0.0132, -0.2187, 0.24132, -0.28392, 0.21006, -0.096928, 0.027931, -0.0048617, 0.00046647, -1.8936e-05),
    12: (-4.6502, -0.064331, 0.022159, -0.011056, 0.0049467, -0.0014807, 0.000269, -2.812e-05, 1.5028e-06, -2.9037e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.6347, 0.2777, 1.62),  # 1
    (7.3607, 0.07, None),
    (-29.6507, 0.5379, 1.55),
    (-1.4193, 0.05, None),
    (1.8319, 0.24, 1.67),  # 5
    (1.2519, 0.4025, None),
    (-3.9718, 0.24, 1.62),
    (6.6183, 0.0802, None),
    (-50.3872, 0.8096, 1.55),
    (-0.7271, 0.05, None),  # 10
    (2.537, 0.4216, 1.54),
    (0.6754, 0.6533, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4205, None),  # 14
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
