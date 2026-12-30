"""Projection lens, 13 elements, focal length 1, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.0, -0.005762, 0.01406, -0.002138, -0.0003525, 0.0001373, -8.226e-06, -1.286e-06, 1.153e-07, 1.018e-08, -9.79e-10),
    2: (-3.798, -0.00693, 0.01305, -0.002017, -3.697e-05, 1.229e-05, -1.622e-06, 1.759e-06, -1.067e-07, -5.995e-08, 6.562e-09),
    15: (0.0, 0.0, 0.0137, 0.0, -0.0003692, 0.0, 1.971e-05, 0.0, 6.282e-06, 0.0, 0.0),
    16: (0.0, 0.0, 0.01347, 0.0, -0.0002296, 0.0, 2.431e-06, 0.0, 9.676e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.556, 1.163, 1.491),  # 1
    (-24.815, 1.164, None),
    (14.056, 0.382, 1.84666),
    (6.105, 3.266, None),
    (-8.749, 0.258, 1.713),  # 5
    (3.325, 2.546, 1.60342),
    (-3.331, 0.258, 1.804),
    (-89.812, 14.42, None),
    (0.0, 2.501, None),
    (4.478, 0.8, 1.84666),  # 10
    (15.392, 1.329, None),
    (-17.969, 0.199, 1.804),
    (2.902, 1.695, 1.497),
    (-4.769, 0.033, None),
    (-4.166, 0.416, 1.491),  # 15
    (-7.396, 0.033, None),
    (10.727, 1.392, 1.48749),
    (-2.868, 0.216, 1.834),
    (5.902, 1.373, 1.497),
    (-6.264, 0.05, None),  # 20
    (18.092, 1.632, 1.497),
    (-4.197, 3.919, None),
    (0.0, 6.185, 1.51633),
    (0.0, -0.01172869, None),  # 24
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
