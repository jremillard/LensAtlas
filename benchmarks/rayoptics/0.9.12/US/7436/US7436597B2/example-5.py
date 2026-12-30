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
    1: (0.0, -0.007197, 0.01402, -0.002063, -0.0003514, 0.0001356, -8.434e-06, -1.271e-06, 1.224e-07, 1.082e-08, -1.143e-09),
    2: (-3.798, -0.008732, 0.01322, -0.002012, -4.304e-05, 1.15e-05, -1.56e-06, 1.807e-06, -9.642e-08, -5.912e-08, 6.15e-09),
    15: (0.0, 0.0, 0.01108, 0.0, 0.0003978, 0.0, -5.396e-05, 0.0, 1.186e-05, 0.0, 0.0),
    16: (0.0, 0.0, 0.01152, 0.0, 0.0004553, 0.0, -5.034e-05, 0.0, 1.469e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.555, 1.164, 1.491),  # 1
    (-16.59, 1.164, None),
    (14.087, 0.382, 1.84666),
    (5.304, 3.005, None),
    (-10.038, 0.258, 1.6516),  # 5
    (3.324, 2.814, 1.60342),
    (-3.324, 0.258, 1.804),
    (78.839, 14.723, None),
    (0.0, 2.166, None),
    (4.629, 0.75, 1.84666),  # 10
    (15.751, 1.579, None),
    (-17.087, 0.199, 1.804),
    (2.782, 1.677, 1.497),
    (-4.932, 0.033, None),
    (-4.446, 0.416, 1.491),  # 15
    (-7.151, 0.033, None),
    (12.318, 1.321, 1.48749),
    (-2.995, 0.216, 1.834),
    (6.936, 1.315, 1.497),
    (-6.024, 0.05, None),  # 20
    (22.705, 1.602, 1.497),
    (-4.134, 3.904, None),
    (0.0, 6.185, 1.51633),
    (0.0, 0.001198076, None),  # 24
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
