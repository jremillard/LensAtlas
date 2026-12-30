"""Zoom lens, 12 elements, 39.4 to 101.3 mm, f/4.66 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21, d25
    1: (4.0, 18.258, 10.05956),
    2: (13.787, 8.471, 31.44776),
    3: (21.503, 0.755, 67.27468),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.3787e-05, -2.3981e-07, 6.9068e-09, -9.5557e-11),
    15: (0.0, 1.7383e-07, 5.6311e-08, -1.7467e-09, 9.6984e-12),
}  # fmt: skip


def rows(d6, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (404.641, 2.7999, 1.834),  # 1
        (41.5187, 1.3715, None),
        (36.166, 5.0772, 1.6228),
        (1366.5271, 0.3388, None),
        (62.8709, 5.0, 1.55671),  # 5
        (-456.8038, d6, None),
        (-45.8939, 1.41, 1.7725),
        (80.5297, 0.75, None),
        (112.9766, 2.42, 1.80518),
        (-45.9472, 2.0, None),  # 10
        (-38.7877, 1.94, 1.58313),
        (140.5472, 4.7, None),
        (0.0, 3.61, None),
        (-28.5955, 2.87, 1.6393),
        (-16.4853, 0.3, None),  # 15
        (30.4574, 3.63, 1.61484),
        (-30.9649, 0.511, None),
        (-20.6067, 1.5, 1.7552),
        (45.3818, 2.6991, None),
        (97.4791, 4.4, 1.60311),  # 20
        (-21.3811, d21, None),
        (-43.7538, 3.61, 1.78472),
        (-23.4657, 1.4222, None),
        (-22.6349, 1.8, 1.691),
        (58.4127, d25, None),  # 25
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
