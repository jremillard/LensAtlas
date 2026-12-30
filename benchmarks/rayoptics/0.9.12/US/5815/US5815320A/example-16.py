"""Zoom lens, 10 elements, 36.11 to 101.58 mm, f/3.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d20
    1: (0.8, 3.2, 14.1, 6.23293),
    2: (5.94, 6.26, 6.77, 24.922701),
    3: (13.98, 5.49, 0.87, 54.134363),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 5.79115e-05, 1.52487e-07, -4.84236e-09),
}  # fmt: skip


def rows(d4, d7, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-51.746, 1.2, 1.80518),  # 1
        (-148.929, 0.15, None),
        (28.469, 2.77, 1.60311),
        (-171.588, d4, None),
        (664.184, 1.0, 1.48749),  # 5
        (29.527, 2.6, None),
        (0.0, d7, None),
        (-13.837, 0.8, 1.48749),
        (-56.653, 0.73, None),
        (19.774, 2.05, 1.80518),  # 10
        (267.805, 2.11, None),
        (30.993, 0.98, 1.80518),
        (9.562, 5.56, 1.58313),
        (-22.733, d14, None),
        (-23.622, 2.8, 1.84666),  # 15
        (-17.496, 0.18, None),
        (-23.624, 1.35, 1.6968),
        (-207.051, 2.78, None),
        (-28.694, 1.55, 1.6968),
        (-1961.185, d20, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
