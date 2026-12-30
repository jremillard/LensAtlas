"""Zoom lens, 11 elements, 10 to 40 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d11, d21
    1: (1.0, 22.85, 3.829308),
    2: (15.52, 15.48, 3.828093),
    3: (22.78, 0.72, 3.829025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-1.4803, -9.6124875e-06, -1.0790938e-05, 2.9441875e-07, -1.2693965e-08),
    21: (-0.5621, -0.0002373825, -5.5681875e-06, -3.0791016e-07, -7.9271484e-09),
}  # fmt: skip


def rows(d5, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (84.694, 1.0, 1.80518),  # 1
        (37.958, 8.0, 1.62041),
        (-500.0, 0.1, None),
        (36.815, 4.96, 1.666),
        (173.484, d5, None),  # 5
        (-554.81, 1.0, 1.7725),
        (11.416, 3.52, None),
        (-55.561, 1.0, 1.7725),
        (24.419, 0.0, None),
        (17.395, 2.8, 1.80518),  # 10
        (1326.514, d11, None),
        (13.456, 2.0, 1.7725),
        (-1190.2, 6.46, None),
        (-10.467, 1.0, 1.80518),
        (21.233, 0.38, None),  # 15
        (48.326, 3.0, 1.748),
        (-14.443, 3.29, None),
        (23.127, 3.6, 1.6968),
        (-34.62, 9.22, None),
        (8.348, 2.0, 1.49176),  # 20
        (7.774, d21, None),  # 21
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
