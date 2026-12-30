"""Zoom lens, 11 elements, 36.55 to 200.151 mm, f/3.52 to 12.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d18, d22
    1: (1.41703, 4.93941, 19.04854, 8.577019),
    2: (3.25, 4.93941, 18.13145, 9.866436),
    3: (17.22, 3.85795, 7.96233, 38.041131),
    4: (22.77715, 3.28381, 2.124, 93.493237),
    5: (23.08225, 3.17553, 1.45, 109.106453),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -3.09596e-06, 1.11174e-07, -3.08077e-09, 3.34129e-11),
    13: (0.0, 6.92497e-05, 5.57752e-07, -7.05724e-09, 1.48072e-10),
    16: (0.0, 6.85988e-06, 4.6736e-08, -2.20779e-09, 7.73062e-12),
    21: (0.0, 2.5779e-05, 7.8006e-08, -1.5033e-10, 1.7915e-12),
}  # fmt: skip


def rows(d6, d10, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-40.75595, 1.45, 1.7495),  # 1
        (-81.60634, 0.1, None),
        (1366.43229, 3.6, 1.497),
        (-42.87094, 0.1, None),
        (26.03176, 3.5, 1.497),  # 5
        (54.32586, d6, None),
        (-40.33227, 1.2, 1.744),
        (16.97173, 1.05, None),
        (26.07554, 2.65, 1.84666),
        (-43.90229, d10, None),  # 10
        (0.0, 0.75, None),
        (204.25358, 3.45, 1.48749),
        (-11.38989, 0.1, None),
        (-13.73086, 1.2, 1.801),
        (11.29168, 7.5, 1.6516),  # 15
        (-93.46173, 1.534, None),
        (344.96551, 3.5, 1.6779),
        (-15.82079, d18, None),
        (-42.07497, 3.6, 1.84666),
        (-19.64084, 1.128, None),  # 20
        (-15.40855, 1.6, 1.7725),
        (56.68411, d22, None),  # 22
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
