"""Zoom lens, 10 elements, 29 to 106.1 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d11, d15, d19
    1: (12.3789, 39.8722, 2.0, 18.2567, 38.500448),
    2: (5.0, 14.7054, 4.9906, 9.4364, 59.415191),
    3: (1.3, 1.38, 10.4578, 1.8, 87.480728),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.6135e-06, -5.8787e-09, -4.199e-12, -1.3049e-15),
    17: (0.0, 1.5037e-05, -9.2992e-10, -3.8455e-11, -7.3023e-13),
    19: (0.0, 7.2172e-07, 3.0418e-08, 6.0296e-11, 3.202e-13),
}  # fmt: skip


def rows(d4, d6, d11, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-184.4995, 2.3, 1.603),  # 1
        (29.182, 6.286, None),
        (43.3451, 4.108, 1.7555),
        (87.446, d4, None),
        (343.536, 1.9, 1.497),  # 5
        (42.7268, d6, None),
        (46.2403, 1.5, 1.84666),
        (22.9759, 5.6, 1.72916),
        (-123.2525, 0.15, None),
        (23.458, 4.73, 1.497),  # 10
        (29807.5862, d11, None),
        (0.0, 1.1, None),
        (-143.8893, 3.5, 1.80518),
        (-19.5966, 1.4, 1.79952),
        (37.1362, d15, None),  # 15
        (77.2187, 4.0, 1.53996),
        (-38.0322, 0.15, None),
        (-67.8566, 1.6, 1.80518),
        (-2667.8957, d19, None),  # 19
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
