"""Zoom lens, 12 elements, 14.55 to 140.01 mm, f/3.78 to 4.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d21, d23
    1: (0.778, 27.986, 10.827, 2.034, 10.101, 32.494492),
    2: (22.488, 5.791, 15.345, 2.114, 7.132, 56.259908),
    3: (43.818, 0.1, 24.345, 0.33, 4.676, 56.431701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.5498e-06, 2.1901e-08, 3.7413e-11, 0.0),
    8: (0.0, 5.7125e-06, -1.8826e-08, -1.2043e-09, 8.1735e-12),
    15: (0.0, -1.5544e-05, -1.2826e-08, 4.4582e-10, -4.685e-12),
    22: (0.0, 3.1293e-06, 1.389e-08, 1.2058e-10, 1.5944e-13),
    23: (0.0, 2.6066e-05, 2.1615e-08, 1.9517e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (92.253, 1.5, 1.84666),  # 1
        (54.366, 8.6, 1.60311),
        (-726.787, 0.1, None),
        (48.804, 5.0, 1.497),
        (157.176, d5, None),  # 5
        (92.29, 0.85, 1.801),
        (15.216, 6.827, None),
        (-29.675, 0.85, 1.744),
        (20.119, 0.1, None),
        (20.429, 4.7, 1.84666),  # 10
        (-31.752, 1.748, None),
        (-17.416, 0.75, 1.741),
        (-63.633, d13, None),
        (0.0, 0.862, None),
        (23.893, 3.75, 1.497),  # 15
        (-32.227, d16, None),
        (-20.715, 0.7, 1.7725),
        (72.399, d18, None),
        (34.516, 4.0, 1.497),
        (-15.986, 0.6, 1.80518),  # 20
        (-21.973, d21, None),
        (30.431, 3.605, 1.497),
        (-93.324, d23, None),  # 23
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
