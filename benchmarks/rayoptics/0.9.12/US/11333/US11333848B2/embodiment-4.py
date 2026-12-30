"""Miniature camera lens, 4 elements, 3.64 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.1704, 0.042204, 0.038644, -0.11125, 0.15419, -0.13755, -0.0088808, -0.0035868),
    3: (-64.003, 0.016103, -0.16692, -0.54346, 1.1569, -0.66393, -0.017497, -0.033789),
    4: (46.633, 0.2029, -0.2657, -0.26034, 0.87919, -0.46827, 0.043395, -0.011023),
    5: (200.08, 0.22834, -0.10329, -0.081741, 0.67226, -1.0103, 0.72166, -0.012183),
    6: (-14.019, -0.13341, -0.18536, 0.90849, -2.2199, 2.5347, -1.2481, -0.0093792),
    7: (-3.7334, -0.16381, 0.12587, -0.091911, 0.046786, -0.011496, 0.00080116, 9.2544e-06),
    8: (-18.738, -0.12654, 0.050749, -0.0041963, -0.0012017, 0.00027544, -1.6256e-05, -3.0964e-08),
    9: (-12.564, -0.068025, 0.020138, -0.0039656, 0.00030085, 1.3924e-05, -2.3658e-06, 1.8745e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.213, None),  # 1
    (1.384, 0.723, 1.54),
    (47.521, 0.079, None),
    (-6.245, 0.259, 1.66),
    (26.381, 0.446, None),  # 5
    (-2.577, 1.05, 1.54),
    (-1.029, 0.388, None),
    (-2.914, 0.357, 1.54),
    (1.799, 0.174, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.634, None),  # 11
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
