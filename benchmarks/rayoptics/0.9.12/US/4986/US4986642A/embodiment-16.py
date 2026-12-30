"""Endoscope objective, 16 elements, 1 mm, f/4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.047675, 0.0029096, 1.4326e-05, 0.0),
    21: (0.0, 0.0, -0.001161, 0.00218993, -0.0012008),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5115, 1.8061),  # 1
    (1.5371, 1.087, None),
    (-31.8363, 0.2366, 1.883),
    (1.9041, 0.4795, None),
    (-40.1042, 0.5435, 1.72),  # 5
    (-3.7756, 0.2621, None),
    (-8.2832, 0.3197, 1.883),
    (3.2302, 0.9655, 1.64769),
    (-2.7685, 0.454, None),
    (-11.0179, 0.4987, 1.883),  # 10
    (1.6746, 0.7673, 1.61293),
    (-3.6458, 0.1151, None),
    (-28.8223, 0.8504, 1.51742),
    (-1.2174, 0.3069, 1.883),
    (-1.5972, 0.2558, None),  # 15
    (0.0, 0.3708, None),
    (-1.6835, 0.2685, 1.7725),
    (1.4105, 0.9591, 1.6727),
    (-9.1132, 0.5882, None),
    (-4.3229, 0.8951, 1.56384),  # 20
    (-2.0426, 0.1279, None),
    (0.0, 0.3197, 1.51633),
    (0.0, 0.7673, None),
    (9.8107, 0.8951, 1.53256),
    (-2.2954, 0.3197, 1.84666),  # 25
    (-3.8478, 0.0639, None),
    (4.5102, 1.0102, 1.72916),
    (-4.5102, 0.3197, 1.72825),
    (3.1093, 0.9463, None),
    (0.0, 1.6432, 1.54869),  # 30
    (0.0, 0.9591, 1.51633),
    (0.0, 4.9348, 1.695),
    (0.0, 0.0013, None),
    (0.0, 0.6918, 1.695),
    (0.0, 0.001, None),  # 35
    (0.0, 0.3197, 1.51633),
    (0.0, -0.1598369, None),  # 37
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
                coefs=[*terms],  # starts with r^2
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
