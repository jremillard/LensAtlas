"""Miniature camera lens, 6 elements, 6.787 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.003733, 0.0001132, 1.48e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 0.002693, -0.0006532, 0.0002544, 0.0, 0.0, 0.0, 0.0),
    4: (-2.812, 0.005451, -0.001799, 8.832e-05, 3.312e-05, 0.0, 0.0, 0.0),
    5: (8.606, 0.01323, -0.007707, 0.001901, -5.9e-05, 0.0, 0.0, 0.0),
    6: (0.0, -0.004971, -0.0009176, -0.0008682, 0.0005769, -7.352e-05, 0.0, 0.0),
    7: (-4.136, -0.002875, 0.005801, -0.002407, 0.0004991, -3.913e-05, 0.0, 0.0),
    8: (0.0, -0.02279, 0.0006271, 0.0008846, -0.0001351, 3.432e-06, 0.0, 0.0),
    9: (0.0, -0.01817, 0.0001683, 0.0001958, -1.229e-05, 1.109e-07, 0.0, 0.0),
    10: (0.0, 0.002155, -0.0001314, -0.0002682, 6.259e-05, -4.129e-06, 0.0, 0.0),
    11: (-3.42, -0.01403, 0.003362, -0.0005815, 8.53e-05, -4.867e-06, -7.135e-08, 9.809e-09),
    12: (0.0, -0.0111, 0.0008831, -1.567e-05, 3.531e-08, -4.004e-08, 2.18e-09, -3.098e-11),
    13: (-6.13, -0.008915, 0.0009295, -7.617e-05, 3.601e-06, -8.993e-08, 9.318e-10, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-124.74, 1.501, 1.5438),  # 1
    (-10.827, 0.276, None),
    (0.0, -0.036, None),
    (5.966, 0.948, 1.5438),
    (-6.359, 0.073, None),  # 5
    (10.079, 0.6, 1.6142),
    (3.0, 0.834, None),
    (11.941, 0.7, 1.6142),
    (6.908, 0.487, None),
    (-23.73, 1.64, 1.5346),  # 10
    (-1.971, 0.523, None),
    (-31.902, 1.145, 1.5346),
    (2.3, 1.3, None),
    (0.0, 0.3, 1.567),
    (0.0, 0.26, None),  # 15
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
