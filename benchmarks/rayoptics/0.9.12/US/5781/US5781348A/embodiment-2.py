"""Zoom lens, 13 elements, 39 to 184.7 mm, f/4 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1456, 5.1283, 2.4445, 18.2183, 7.930853),
    2: (13.9265, 3.3381, 4.2347, 10.5213, 27.822606),
    3: (23.6373, 2.4329, 5.1399, 5.4203, 50.903003),
    4: (30.4002, 1.8932, 5.6796, 1.8932, 74.726554),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9968, -2.09374e-05, -5.62266e-08, -3.18563e-10, -7.24641e-12),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (65.2395, 4.039, 1.48749),  # 1
        (-43.6661, 1.389, 1.84666),
        (-71.1881, d3, None),
        (-39.3377, 1.01, 1.835),
        (21.928, 0.884, None),  # 5
        (18.9681, 3.029, 1.78472),
        (-59.8735, 0.757, None),
        (-21.9898, 1.01, 1.835),
        (2328.2941, d9, None),
        (351.985, 2.146, 1.5168),  # 10
        (-20.2634, d11, None),
        (0.0, 2.727, None),
        (-40.8344, 1.262, 1.58518),
        (-63.1068, 0.884, None),
        (29.754, 3.155, 1.48749),  # 15
        (-15.2696, 1.01, 1.84666),
        (-25.6097, 1.767, None),
        (-34.1715, 1.641, 1.49108),
        (-25.8162, d19, None),
        (-91.9033, 3.282, 1.84666),  # 20
        (-25.0732, 0.757, None),
        (-47.1652, 1.262, 1.835),
        (1154.6027, 4.922, None),
        (-15.2572, 1.515, 1.835),
        (-104.7092, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
