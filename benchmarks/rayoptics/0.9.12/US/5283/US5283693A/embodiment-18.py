"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (20.252, 48.346166),
    2: (11.133, 59.316327),
    3: (4.5, 74.383616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.2871e-05, -2.8012e-07, 9.156e-10, -3.257e-11, -5.8439e-14),
    4: (0.0, -7.0652e-05, 9.3125e-08, -7.8474e-09, 5.9428e-11, -2.6648e-13),
    5: (0.0, -1.1756e-05, 6.0328e-08, -5.5423e-10, -2.0385e-12, 8.0285e-14),
    7: (0.0, 5.9648e-05, -1.5359e-08, -3.2229e-09, -8.7921e-12, -3.2969e-13),
    8: (0.0, 0.00012623, 3.2165e-07, 1.6974e-09, -1.8043e-11, -4.0599e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (80.991, 1.5, 1.765),  # 1
        (14.444, 4.825, None),
        (55.705, 3.5, 1.7552),
        (-1144.125, d4, None),
        (14.411, 6.0, 1.5817),  # 5
        (-170.676, 3.875, None),
        (-52.669, 4.1, 1.84666),
        (1243.441, d8, None),  # 8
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
