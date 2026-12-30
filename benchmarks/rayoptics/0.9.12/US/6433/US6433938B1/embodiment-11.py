"""Zoom lens, 12 elements, 28.967 to 135.28 mm, f/4.928 to 7.177. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 17.536, 10.138, 38.288),
    2: (16.214, 8.141, 3.951, 58.5),
    3: (32.97, 1.386, 0.855, 75.361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -2.566e-05, -4.963e-08, -3.0611e-11, -8.3544e-14),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (213.992, 2.7, 1.80518),  # 1
        (52.239, 6.75, 1.56384),
        (-274.542, 0.2, None),
        (43.295, 4.6, 1.60562),
        (194.322, d5, None),  # 5
        (228.798, 1.6, 1.7725),
        (15.51, 4.358, None),
        (-53.699, 1.5, 1.713),
        (37.564, 0.2, None),
        (26.272, 3.45, 1.84666),  # 10
        (-104.639, 0.85, None),
        (-38.725, 1.35, 1.7725),
        (-6672.969, d13, None),
        (0.0, 1.0, None),
        (44.199, 2.8, 1.48749),  # 15
        (-46.651, 0.2, None),
        (28.178, 2.8, 1.48749),
        (-602.831, 4.212, None),
        (-33.98, 1.54, 1.80809),
        (-215.45, d20, None),  # 20
        (36.879, 4.9, 1.51633),
        (-42.083, 8.329, None),
        (-251.989, 1.7, 1.762),
        (104.273, d24, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
