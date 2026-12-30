"""Zoom lens, 10 elements, 18.56 to 53.4 mm, f/3.63 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d12, d15, d19
    1: (30.32, 2.56, 9.43, 34.830455),
    2: (9.95, 6.68, 5.31, 49.072261),
    3: (2.84, 9.66, 2.32, 65.53708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -3.62754e-06, 6.47274e-08, -1.3922e-09, 6.95422e-12, 0.0),
    17: (0.0, 3.46999e-05, 3.58952e-07, -5.442e-09, 3.00264e-11, 4.77554e-14),
}  # fmt: skip


def rows(d6, d12, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (50.0, 1.5, 1.712995),  # 1
        (13.983, 5.5, None),
        (-130.422, 1.2, 1.58),
        (26.854, 0.15, None),
        (20.407, 3.1, 1.84666),  # 5
        (43.18, d6, None),
        (111.324, 1.7, 1.517417),
        (-40.621, 0.6, None),
        (0.0, 5.52, None),
        (16.735, 0.8, 1.84666),  # 10
        (11.736, 4.5, 1.48749),
        (-51.155, d12, None),
        (-30.994, 0.75, 1.625882),
        (10.339, 2.6, 1.740769),
        (34.587, d15, None),  # 15
        (-39.73, 1.47, 1.58306),
        (-62.63, 0.09, None),
        (-254.157, 3.4, 1.51633),
        (-18.291, d19, None),  # 19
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
