"""Zoom lens, 6 elements, 1 to 2.94 mm, f/2.85 to 5.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15
    1: (2.49, 1.98, 0.53, 0.943057),
    2: (0.43, 0.57, 1.85, 0.943872),
    3: (0.38, 0.29, 2.22, 0.942512),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0222, 0.0154317, 0.00968593, -0.00933659, -0.00659126),
    8: (-1.83735, 0.0705969, -0.0275995, 0.0318968, -0.0180873),
}  # fmt: skip


def rows(d6, d7, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (2.652, 0.27, 1.719995),  # 1
        (1.31, 0.34, None),
        (3.511, 0.21, 1.693501),
        (1.332, 0.55, None),
        (1.876, 0.4, 1.84666),  # 5
        (2.795, d6, None),
        (0.0, d7, None),
        (1.187, 0.67, 1.583126),
        (-6.02, 0.08, None),
        (4.554, 0.32, 1.84666),  # 10
        (1.058, 0.15, None),
        (2.733, 0.4, 1.806098),
        (-6.454, d13, None),
        (0.0, 0.82, 1.51633),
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
