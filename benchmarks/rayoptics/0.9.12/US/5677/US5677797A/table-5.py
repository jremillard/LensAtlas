"""Magnifier with relay for a head-worn display, 12.6994 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 3.5767e-05, -3.981e-07, 9.6546e-11, 6.528e-12, -1.8338e-14, 1.4217e-17),
    5: (3.0, -4.0266e-06, 3.7251e-09, 1.6823e-12, -2.7119e-15, -1.6179e-18, 2.1053e-21),
    7: (3.0, -4.0266e-06, 3.7251e-09, 1.6823e-12, -2.7119e-15, -1.6179e-18, 2.1053e-21),
    9: (0.0, 5.1088e-05, -2.5708e-07, 9.0072e-10, -8.1972e-12, 1.3515e-13, 7.791e-15),
    11: (-3.0, -1.1979e-05, -3.3923e-08, 2.3905e-08, -3.3927e-10, -7.8411e-12, 8.1855e-14),
    12: (0.0, 0.00016472, 4.4818e-07, -8.3847e-09, 3.6895e-10, -1.4279e-11, 1.0703e-13),
    14: (0.0, -0.00018438, -9.9513e-08, -2.6028e-09, -1.0879e-11, 9.1252e-14, 3.9037e-16),
    15: (4.9135, 0.00063732, -4.8046e-06, 6.9076e-09, 3.2987e-11, 3.7699e-13, -1.5267e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 19.2, None),  # 1
    (-39.0498, 9.0, 1.49354),
    (-17.9894, 45.95952, None),
    (282.1433, 10.56, 1.49354),
    (-87.4037, 0.192, None),  # 5
    (282.1433, 10.56, 1.49354),
    (-87.4037, 87.42074, None),
    (120.0007, 6.0, 1.49354),
    (-24.1565, 0.17199, None),
    (42.5859, 6.0, 1.49354),  # 10
    (-16.7302, 0.5, None),
    (-12.69, 2.5, 1.59495),
    (-51.5704, 16.33042, None),
    (12.3395, 7.0, 1.49354),
    (-27.4252, 7.35972, None),  # 15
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
