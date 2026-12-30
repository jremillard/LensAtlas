"""Zoom lens for a video camera, 6 elements, 9 to 54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d6, d8, d13
    1: (2.515, 8.43, 33.274, 28.0609),
    2: (26.524, 8.673, 9.022, 28.0611),
    3: (40.381, 3.299, 0.539, 28.0605),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00014161, 8.7747e-07, -1.2202e-08, 0.0),
    7: (0.0, -2.4592e-05, 5.439e-07, 7.6752e-09, 0.0),
    11: (0.0, 0.0, 0.0, 4.1303e-08, -7.0272e-10),
    13: (0.0, 0.00017675, 4.1044e-07, -1.8538e-09, 0.0),
}  # fmt: skip


def rows(d4, d6, d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (40.641, 2.0, 1.80518),  # 1
        (25.605, 2.878, None),
        (28.2162, 10.4998, 1.60729),
        (-129.944, d4, None),
        (-19.4397, 0.6877, 1.863),  # 5
        (17.7928, d6, None),
        (-39.3284, 2.2979, 1.84666),
        (-17.9568, d8, None),
        (0.0, 13.0428, None),
        (-9.4649, 0.9, 1.84666),  # 10
        (-17.8283, 0.2771, None),
        (28.7807, 3.9688, 1.60311),
        (-10.209, d13, None),  # 13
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
