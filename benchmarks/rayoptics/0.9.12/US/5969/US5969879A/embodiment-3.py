"""Zoom lens, 10 elements, 9.99 to 29.92 mm, f/2.81 to 2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (4.302, 14.877, 4.93, 5.763, 5.0),
    2: (11.822, 7.357, 3.636, 7.054, 5.0),
    3: (15.584, 3.595, 4.06, 6.637, 5.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-4.039091, 4.8185e-05, -2.42236e-06, 1.17089e-07, -2.11988e-09),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (57.11, 1.0, 1.847),  # 1
        (26.316, 5.66, 1.62),
        (727.639, 0.1, None),
        (24.338, 4.04, 1.744),
        (90.011, d5, None),  # 5
        (418.807, 0.8, 1.806),
        (7.258, 3.03, None),
        (-24.535, 1.03, 1.518),
        (8.556, 2.03, 1.847),
        (54.543, d10, None),  # 10
        (0.0, 1.0, None),
        (17.457, 2.06, 1.774),
        (-23.012, 1.013, None),
        (-13.992, 0.8, 1.728),
        (-56.548, d15, None),  # 15
        (17.785, 1.85, 1.847),
        (8.487, 2.97, 1.589),
        (-17.827, d18, None),
        (0.0, 5.0, 1.517),
        (0.0, d20, None),  # 20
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
