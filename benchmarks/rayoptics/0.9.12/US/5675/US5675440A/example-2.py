"""Zoom lens, 6 elements, 39.32 to 101.34 mm, f/4.66 to 9.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10
    1: (16.823, 8.465562),
    2: (8.742, 31.499285),
    3: (3.7, 68.536284),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.191e-05, -3.604e-07, -1.6744e-09, 2.4596e-14),
    6: (0.0, 4.5816e-05, 1.7651e-07, 1.2401e-09, -4.7294e-13),
}  # fmt: skip


def rows(d5, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (17.985, 2.0, 1.52542),  # 1
        (12.5295, 7.181, None),
        (49.6819, 1.5, 1.739998),
        (17.2812, 8.636, 1.571351),
        (-15.418, d5, None),  # 5
        (-39.7865, 0.05, 1.52288),
        (-80.004, 3.5, 1.575006),
        (-27.3153, 5.605, None),
        (-11.776, 1.6, 1.740999),
        (-40.0269, d10, None),  # 10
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
