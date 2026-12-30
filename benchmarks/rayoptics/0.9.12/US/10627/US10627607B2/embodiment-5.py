"""Wide-angle lens, 7 elements, 2.53 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.0, 0.0043203, -0.00029164, 1.1208e-05, -2.9224e-07, 4.2773e-09),
    2: (-1.9238, 0.0091734, -0.00035354, -1.4839e-05, -1.591e-06, 1.8029e-07),
    3: (-0.2149, 0.00045369, 2.4874e-05, 7.217e-07, 2.0799e-08, -2.2134e-09),
    4: (-4.4268, 0.00026659, -5.9363e-05, 3.5119e-06, 6.3006e-08, 0.0),
    5: (-1.1217, -0.0065306, -0.0014835, -0.00037511, -4.7896e-05, 0.0),
    6: (0.0, -0.043693, -0.0013763, 0.001055, 0.00013809, 0.0),
    8: (1.6894, -0.029104, -0.022295, 0.011713, -0.045492, 4.9519e-16),
    9: (1.8859, -0.048109, -0.10648, 0.043818, 0.026793, 4.9519e-16),
    10: (0.4072, -0.022725, -0.080761, 0.052006, 0.02473, 4.9519e-16),
    11: (0.0, -0.042906, 0.027461, -0.0030452, 0.0010184, 0.0),
    12: (2.9904, -0.046039, -0.0084463, -0.00051335, 3.9363e-05, 0.0),
    13: (-34.8764, 0.026022, -0.02046, 0.0033367, -0.00011112, 0.0),
    14: (6.877, -0.078271, 0.0093639, 0.00059036, -0.00011851, 0.0),
    15: (-7.0491, -0.026155, 0.0028461, -0.00019259, 4.6563e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (54.015, 1.476, 1.5441),  # 1
    (4.555, 2.736, None),
    (-6.273, 2.852, 1.6142),
    (-4.266, 0.158, None),
    (3.671, 1.336, 1.5441),  # 5
    (10.188, 0.34, None),
    (0.0, 0.028, None),
    (5.437, 0.952, 1.5441),
    (-2.143, 0.049, None),
    (-1.829, 0.591, 1.65038),  # 10
    (-13.784, 0.23, None),
    (4.859, 1.07, 1.5311),
    (-4.922, 0.172, None),
    (7.296, 0.941, 1.5348),
    (1.751, 0.38, None),  # 15
    (0.0, 0.11, 1.5168),
    (0.0, 0.505, None),  # 17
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
