"""Zoom lens with 12.6 times range, long back focus, 3, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d15, d18, d36
    1: (0.57343, 44.42402, 3.0, 56.99039),
    2: (44.1407, 2.7126, 1.1441, 56.97367),
}

ASPHERES = {  # surface: K, A4, A6
    24: (0.0, 9.715045e-08, -2.194778e-10),
    29: (0.0, -3.025447e-08, 1.899578e-10),
}  # fmt: skip


def rows(d8, d15, d18, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (-2337.7, 2.5, 1.80518),  # 1
        (107.51, 3.84, None),
        (330.35, 8.4, 1.43387),
        (-123.7, 0.15, None),
        (181.98, 8.36, 1.497),  # 5
        (-158.76, 0.15, None),
        (52.34, 10.76, 1.6968),
        (237.88, d8, None),
        (61.1, 1.0, 1.883),
        (18.77, 3.8, None),  # 10
        (-63.98, 0.8, 1.804),
        (82.33, 3.76, None),
        (-16.14, 0.8, 1.7725),
        (307.48, 3.2, 1.92286),
        (-28.88, d15, None),  # 15
        (-26.2, 0.9, 1.7725),
        (29.28, 3.7, 1.80518),
        (-786.13, d18, None),
        (0.0, 1.44, None),
        (184.65, 5.8, 1.5927),  # 20
        (-34.15, 0.15, None),
        (795.29, 8.9, 1.51112),
        (-21.19, 1.3, 1.883),
        (-77.44, 14.0, None),
        (107.76, 6.0, 1.50137),  # 25
        (-111.53, 0.15, None),
        (117.66, 6.4, 1.50137),
        (-91.15, 0.15, None),
        (-248.16, 1.7, 1.883),
        (47.81, 9.5, 1.50048),  # 30
        (-55.27, 0.15, None),
        (295.02, 1.6, 1.834),
        (33.97, 9.5, 1.48749),
        (-115.62, 0.15, None),
        (41.25, 7.2, 1.48749),  # 35
        (-216.98, d36, None),  # 36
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
print(json.dumps(out))
