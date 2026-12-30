"""Zoom lens, 4 elements, 2.1 to 4.1 mm, f/3.26 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (5.712, 0.757, 0.8841454),
    2: (2.892, 1.217, 0.9058678),
    3: (1.418, 1.675, 0.9288832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0057609, -0.00031656, -0.00011109, 8.596e-06),
    2: (0.0, 0.010958, 0.00069338, -0.0011295, 0.0),
    4: (0.0, 0.00013736, -0.0079399, 0.011403, 0.0003198),
    6: (0.0, 0.054167, 0.015475, -0.0020373, 0.019488),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (8.554, 0.8, 1.522),  # 1
        (2.283, d2, None),
        (0.0, 1.0, None),
        (2.248, 1.923, 1.84839),
        (-1.508, 1.0, 1.84666),  # 5
        (6.295, d6, None),
        (0.0, 1.0, 1.5168),
        (0.0, d8, None),  # 8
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
