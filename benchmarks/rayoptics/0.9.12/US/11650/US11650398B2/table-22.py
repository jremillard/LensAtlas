"""Miniature camera lens, 6 elements, 6.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0087163, -0.017572, 0.023512, -0.015363, 0.0041748, 0.00076063, -0.00073937, 0.00014342, -7.8342e-06),
    2: (0.0, 0.0017385, -0.080027, 0.19387, -0.25435, 0.21644, -0.12224, 0.044683, -0.0095843, 0.00090488),
    3: (-0.0001, 0.010951, -0.062759, 0.16523, -0.23384, 0.21174, -0.12777, 0.049622, -0.011065, 0.0010418),
    4: (-99.0, -0.034647, 0.044348, -0.0030386, -0.064314, 0.069944, -0.025875, -0.0010254, 0.0027511, -0.00046811),
    5: (33.4728, -0.034289, 0.050703, 0.089246, -0.29702, 0.35935, -0.22221, 0.069496, -0.0087127, 0.0),
    6: (3.4151, -0.022395, 0.090826, -0.28225, 1.0085, -2.2454, 2.9891, -2.3147, 0.96342, -0.16684),
    8: (85.2317, -0.098412, 0.087295, -0.24127, 0.84262, -1.7408, 2.2358, -1.7262, 0.73145, -0.13072),
    9: (97.6217, -0.098101, 0.068601, -0.11026, 0.26646, -0.39246, 0.3739, -0.21634, 0.068065, -0.0088982),
    10: (43.0769, -0.017158, -0.066558, 0.071809, -0.070595, 0.049518, -0.025188, 0.0079543, -0.0013041, 8.3237e-05),
    11: (0.0, 0.0035358, -0.067382, 0.067102, -0.049816, 0.025319, -0.0089128, 0.0019699, -0.00023611, 1.1545e-05),
    12: (24.3616, -0.21765, 0.09465, -0.02153, 0.0014397, -8.6483e-05, 0.00011804, -2.7413e-05, 2.359e-06, -7.1421e-08),
    13: (-13.9096, -0.13283, 0.064626, -0.020378, 0.0040344, -0.0005107, 3.8524e-05, -1.5614e-06, 2.7062e-08, -5.5533e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8534, 0.3428, 1.55),  # 1
    (3.9578, 0.12, None),
    (2.4469, 0.8268, 1.55),
    (-1301.3061, 0.0799, None),
    (12.3054, 0.342, 1.67),  # 5
    (3.2463, 0.2916, None),
    (0.0, 0.4089, None),
    (13.5935, 0.2375, 1.55),
    (12.5521, 0.987, None),
    (-10.2901, 0.5303, 1.67),  # 10
    (-4.7805, 0.5042, None),
    (11.0078, 0.3, 1.55),
    (2.3131, 1.0153, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.3137, None),  # 15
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
