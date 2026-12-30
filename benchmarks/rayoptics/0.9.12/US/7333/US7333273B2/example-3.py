"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d21
    1: (34.4246, 1.8235, 9.2265, 38.49996),
    2: (9.4609, 6.0609, 4.9953, 51.50874),
    3: (1.1, 9.2463, 1.7982, 66.49996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 6.4786e-06, 7.0007e-09, -5.0998e-11, 8.3527e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (60.7025, 1.0, 1.6727),  # 1
        (20.1309, 0.15, 1.55389),
        (18.0307, 7.882, None),
        (-67.9454, 1.0, 1.51633),
        (33.0065, 5.1397, None),  # 5
        (49.5584, 3.2468, 1.84666),
        (256.707, d7, None),
        (111.0735, 2.5188, 1.58144),
        (-40.898, 0.1, None),
        (19.5663, 3.6188, 1.51633),  # 10
        (-42.8673, 1.0, 1.80518),
        (144.3448, d12, None),
        (0.0, 3.061, None),
        (-43.931, 3.0, 1.80518),
        (-13.9063, 1.0, 1.7725),  # 15
        (41.4061, d16, None),
        (-124.996, 2.6553, 1.51633),
        (-18.7086, 0.1, None),
        (67.1213, 4.5017, 1.51633),
        (-15.4403, 1.0, 1.80518),  # 20
        (-46.9391, d21, None),  # 21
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
