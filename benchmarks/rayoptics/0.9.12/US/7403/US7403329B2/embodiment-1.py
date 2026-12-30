"""Zoom lens, 6 elements, 4.539 to 12.901 mm, f/2.54 to 4.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d15
    1: (10.23627, 5.18649, 1.35264),
    2: (3.79486, 10.56797, 1.35528),
    3: (1.5, 16.02634, 1.35529),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0018236, 2.4632e-05, -1.0007e-05),
    6: (0.0, -0.0010581, -2.1424e-05, -2.7764e-06),
}  # fmt: skip


def rows(d4, d10, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (105.4577, 0.7, 1.7432),  # 1
        (3.9727, 2.0, None),
        (7.8813, 1.8, 1.84666),
        (15.2512, d4, None),
        (0.0, -0.2989, None),  # 5
        (4.1711, 2.4, 1.7432),
        (14.0, 0.5, 1.84666),
        (4.0392, 0.4, None),
        (17.9917, 1.3, 1.6968),
        (-9.036, d10, None),  # 10
        (10.0255, 1.4, 1.48749),
        (0.0, 0.6, 1.48749),
        (0.0, 1.8, None),
        (0.0, 0.6, 1.51633),
        (0.0, d15, None),  # 15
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
