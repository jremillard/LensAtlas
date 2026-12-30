"""Miniature camera lens, 7 elements, 4.804 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.32, -0.00983, 0.00047, 0.00275, 0.00105, -0.00106, 8.82e-05, 1.73e-05),
    2: (7.15, -0.013, 0.0431, -0.0184, 0.00551, -0.00195, 0.000217, 1.91e-05),
    3: (1.98, -0.0186, 0.0608, -0.0367, 0.0113, -0.00385, 0.00145, -0.000249),
    4: (-6.75, -0.0173, -0.0192, 0.0618, -0.0965, 0.0782, -0.0304, 0.00455),
    5: (-570.0, -0.0636, 0.0766, -0.156, 0.181, -0.116, 0.0387, -0.00514),
    6: (23.2, -0.0453, 0.104, -0.198, 0.182, -0.0999, 0.0314, -0.00418),
    7: (-371.0, -0.0562, 0.0942, -0.112, 0.0677, -0.0193, 0.0021, -5.81e-05),
    8: (-886.0, -0.0699, 0.0455, -0.0288, 0.0114, 0.000519, -0.00162, 0.000298),
    9: (-4.36, -0.0311, -0.019, 0.0387, -0.0419, 0.0189, -0.0039, 0.00032),
    10: (-2.51, -0.124, 0.0543, 0.0153, -0.0325, 0.0144, -0.00269, 0.000185),
    11: (-6.99, 0.0219, -0.106, 0.09, -0.0414, 0.00979, -0.00116, 5.78e-05),
    12: (-114.0, 0.0772, -0.127, 0.0758, -0.0253, 0.00473, -0.000458, 1.77e-05),
    13: (-10.4, -0.154, 0.0471, -0.00501, -0.000178, 8.71e-05, -7.07e-06, 1.73e-07),
    14: (-4.59, -0.0905, 0.0352, -0.00829, 0.00117, -9.67e-05, 4.4e-06, -8.57e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.853, 0.358, 1.6667),  # 1
    (7.18, 0.008, None),
    (2.86, 0.852, 1.5462),
    (5.899, 0.403, None),
    (235.215, 1.106, 1.6667),  # 5
    (11.894, 0.096, None),
    (-91.331, 0.242, 2.1584),
    (12.415, 0.072, None),
    (4.661, 0.447, 1.6407),
    (2.702, 0.015, None),  # 10
    (1.592, 0.488, 1.5462),
    (4.041, 0.272, None),
    (1.809, 0.923, 1.5363),
    (1.48, 0.535, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.413, None),  # 16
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
