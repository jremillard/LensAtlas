"""Zoom lens for a projector, telecentric to the panel, 7 elements, 77 to 147 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d8, d14, d15
    1: (61.03007, 3.47412, 8.12991, 65.2131, 241.1814),
    2: (56.64552, 5.61144, 31.3216, 44.2686, 240.1748),
    3: (52.51893, 4.12443, 50.62577, 30.578, 239.4158),
    4: (48.51087, 2.06164, 67.61361, 19.6611, 239.3367),
    5: (45.0, 0.1, 82.74717, 10.0, 239.4276),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.0976, 1.0827e-06, 1.6833e-10, 5.4236e-13, -2.7309e-16),
}  # fmt: skip


def rows(d4, d8, d14, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (239.049535, 5.32537076, 1.67857),  # 1
        (-105.88438, 0.1, None),
        (66.5301578, 4.31209486, 1.552182),
        (-474.56118, d4, None),
        (209.288548, 3.33177623, 1.639779),  # 5
        (-165.17303, 0.1, None),
        (-154.23578, 3.0, 1.751253),
        (54.3591895, d8, None),
        (-24.569351, 6.53898192, 1.734222),
        (200.404503, 0.84536955, None),  # 10
        (779.646588, 6.9068419, 1.743972),
        (-54.436596, 0.1, None),
        (398.509445, 11.592392, 1.648215),
        (-37.966694, d14, None),
        (0.0, d15, None),  # 15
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
print(json.dumps(out))
