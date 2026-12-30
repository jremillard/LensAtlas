"""Miniature camera lens, 6 elements, 4.172 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.532, -0.0104, 0.00825, -0.0125, 0.0134, -0.00969, 0.00322, -0.000365),
    2: (0.858, -0.00932, -0.00186, 0.00361, -0.000709, -0.0084, 0.00664, -0.0025),
    3: (-16.7, 0.0128, -0.0453, -0.00215, 0.0345, -0.0651, 0.0315, -0.00473),
    4: (5.3, -0.0575, -0.037, -0.0324, 0.0545, -0.061, 0.0249, -0.000821),
    5: (0.0, -0.0794, -0.0435, -0.0538, -0.00542, 0.0264, 0.00323, -0.00235),
    6: (0.0, -0.0412, 0.0479, -0.142, 0.149, -0.0877, 0.0209, 0.00088),
    7: (3.97, -0.0295, 0.0358, 0.0668, -0.0569, -0.0113, 0.0221, -0.00417),
    8: (-0.268, 0.011, -0.0389, 0.0549, -0.0371, 0.0161, -0.00248, 0.000188),
    9: (-4.27, 0.0194, -0.187, 0.365, -0.435, 0.304, -0.111, 0.016),
    10: (-4.09, -0.16, 0.242, -0.257, 0.171, -0.0639, 0.0123, -0.000964),
    11: (-8.99, -0.16, 0.0309, -0.00202, -0.000271, 1.18e-05, 7.23e-06, -6.61e-07),
    12: (-4.51, -0.113, 0.017, -0.00294, 0.000306, -1.68e-05, 4.41e-07, -9.47e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.845, 0.413, 1.6683),  # 1
    (2.692, 0.26, None),
    (3.281, 0.415, 1.514),
    (6.615, 0.28, None),
    (83.557, 0.235, 1.639),  # 5
    (83.465, 0.216, None),
    (-3.0, 0.563, 1.7057),
    (-1.611, 0.078, None),
    (-1.642, 0.25, 2.0025),
    (-3.511, 0.266, None),  # 10
    (1.464, 0.935, 1.6018),
    (1.572827, 0.703, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.687, None),  # 14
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
