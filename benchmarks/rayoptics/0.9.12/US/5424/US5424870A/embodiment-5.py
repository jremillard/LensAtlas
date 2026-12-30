"""Zoom lens, 5 elements, 39.3 to 77.6 mm, f/4.1 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.0, 17.308, 10.83903),
    2: (3.8, 11.648, 25.734577),
    3: (7.5, 7.433, 44.526655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (3.3721, 4.6134e-07, 2.8938e-07, -1.5511e-08, 6.0835e-11, 7.0871e-12),
    8: (-1.62062, 4.3647e-06, -2.6203e-07, 5.0781e-09, -1.6543e-11, -4.9386e-13),
    9: (-0.42909, -2.8486e-07, 1.1955e-07, 8.6884e-09, -1.3559e-10, 5.3816e-13),
    10: (-14.614, -1.927e-05, 4.4761e-07, -1.2581e-09, -1.3658e-11, 6.5682e-14),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (13.756, 2.426, 1.5168),  # 1
        (18.761, 1.4, None),
        (-63.943, 1.0, 1.7552),
        (-57.715, d4, None),
        (-24.364, 5.0, 1.8335),  # 5
        (-41.907, 5.776, None),
        (47.566, 2.801, 1.5168),
        (-19.233, d8, None),
        (-24.253, 1.5, 1.7425),
        (151.467, d10, None),  # 10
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
