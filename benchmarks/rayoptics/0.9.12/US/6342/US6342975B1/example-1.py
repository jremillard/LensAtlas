"""Zoom lens, 7 elements, 38.9 to 145.15 mm, f/4.62 to 12.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (0.5, 14.0868, 9.201681),
    2: (6.1211, 7.108, 34.502105),
    3: (9.6928, 2.8567, 80.088719),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00027641, -2.7527e-06, 2.9213e-08, -4.1486e-11),
    2: (0.0, -0.00027845, -4.5362e-06, 4.2557e-08, 4.0708e-10),
    3: (0.0, 8.7655e-05, -2.2755e-06, -3.4745e-08, 1.2212e-09),
    8: (0.0, 0.00022493, 3.2015e-06, -1.1378e-07, 2.573e-09),
    12: (0.0, 0.00012505, 8.6413e-07, -4.7503e-09, 5.9384e-11),
    13: (0.0, 8.1073e-05, 3.4403e-06, -4.1582e-08, 2.8978e-10),
    14: (0.0, 6.287e-05, 4.113e-06, -5.1469e-08, 3.5889e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (22.9157, 2.2304, 1.72916),  # 1
        (20.4736, 0.5548, None),
        (52.4437, 2.7, 1.497),
        (-26.6843, d4, None),
        (-26.2707, 0.46, 1.762),  # 5
        (16.1652, 0.1, None),
        (11.1078, 3.7689, 1.6393),
        (-374.8801, 1.25, None),
        (0.0, 0.85, None),
        (-102.9183, 1.65, 1.48749),  # 10
        (-11.3908, d11, None),
        (-10.1856, 3.7369, 1.84666),
        (-10.1283, 0.155, None),
        (-10.0505, 0.8, 1.618),
        (-160.8158, d15, None),  # 15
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
