"""Miniature camera lens, 6 elements, 3.95 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-17.054, -0.0022088, -0.023817, 0.010219, -0.013798, 0.017587, -0.0040642, 0.0),
    2: (-18.294, -0.19983, 0.086135, 0.046894, -0.066806, 0.036969, -0.0023032, 0.0),
    4: (-7.9066, -0.13805, -0.02926, 0.12893, -0.071088, 0.0066247, -0.0041008, 0.0),
    5: (-5.9188, -0.028009, -0.26379, 0.4021, -0.34785, 0.15665, -0.032267, 0.0),
    6: (-20.25, 0.0097257, -0.092986, 0.12734, -0.1284, 0.051676, -0.0026464, 0.0),
    7: (-0.045433, -0.073842, 0.15072, -0.22907, 0.17637, -0.082065, 0.019308, 0.0),
    8: (-4.57, -0.14729, 0.024249, -0.030233, -0.016827, 0.04572, -0.013337, 0.0),
    9: (-23.344, -0.046316, -0.051526, 0.029264, -0.021802, 0.020292, -0.0050774, 6.5294e-05),
    10: (-6.2336, -0.0050481, -0.0304, -0.0092804, 0.044876, -0.026661, 0.0060873, -0.00045345),
    11: (-3.2158, -0.097741, 0.034843, -0.034944, 0.037611, -0.01662, 0.0039778, -0.00040517),
    12: (-1.0, -0.1036, -0.04882, 0.0814, -0.051963, 0.017976, -0.0034245, 0.00027816),
    13: (-5.6887, -0.057045, 0.015594, -0.003227, 0.00029972, 2.0989e-06, -3.0472e-06, 1.8496e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.238, 0.37, 1.544),  # 1
    (3.562, 0.049, None),
    (0.0, 0.067, None),
    (2.35, 0.572, 1.544),
    (-8.608, 0.07, None),  # 5
    (-14.356, 0.25, 1.64),
    (4.276, 0.251, None),
    (3.994, 0.314, 1.544),
    (12.162, 0.419, None),
    (-1.642, 0.605, 1.544),  # 10
    (-1.024, 0.03, None),
    (4.037, 0.895, 1.544),
    (1.212, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.66, None),  # 15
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
