"""Zoom lens, 6 elements, 24 to 48 mm, f/4.3 to 8.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (5.4, 6.326103),
    2: (3.08, 12.932066),
    3: (0.34, 28.532276),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.000257305, 4.58244e-06, -1.08442e-07, 5.15567e-09, 0.0),
    10: (0.0, 0.000183292, -3.38731e-06, 3.70586e-07, -1.05634e-08, 1.13743e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (10.307, 1.25, 1.60342),  # 1
        (15.576, 1.1, None),
        (-13.492, 0.8, 1.84666),
        (-28.985, 0.85, None),
        (0.0, 1.3, None),  # 5
        (-40.342, 1.3, 1.58306),
        (-48.693, 0.2, None),
        (19.747, 2.5, 1.51633),
        (-10.539, d9, None),
        (-29.118, 1.9, 1.58306),  # 10
        (-23.584, 4.52, None),
        (-7.278, 1.1, 1.712995),
        (-29.059, d13, None),  # 13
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
