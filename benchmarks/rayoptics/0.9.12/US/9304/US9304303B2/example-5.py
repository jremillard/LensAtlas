"""Zoom lens, 15 elements, 5.08 to 96.2 mm, f/3.1 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d20, d23, d25
    1: (0.6, 16.559, 4.694, 4.75, 2.532207),
    2: (11.747, 6.152, 8.342, 15.075, 2.530067),
    3: (22.737, 0.1, 10.12, 19.581, 2.519648),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0192, -0.00012328129, -6.1500027e-06, 4.5743699e-07, -1.4914037e-08),
    19: (0.0, -0.0015593265, 5.0232743e-05, -1.1634268e-05, 5.1061706e-07),
    20: (0.0, -0.00034648925, 7.5190352e-05, -9.6402037e-06, 5.3028998e-07),
}  # fmt: skip


def rows(d5, d11, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (52.241, 0.8, 1.90366),  # 1
        (20.837, 3.695, 1.497),
        (14579.385, 0.1, None),
        (22.429, 2.802, 1.7725),
        (163.545, d5, None),  # 5
        (53.461, 0.6, 1.91082),
        (8.109, 3.623, None),
        (-8.308, 0.5, 1.883),
        (10.928, 0.01, 1.514),
        (10.928, 1.452, 1.94595),  # 10
        (-33.933, d11, None),
        (0.0, 0.4, None),
        (6.352, 1.969, 1.76802),
        (31.977, 0.01, 1.514),
        (31.977, 0.5, 1.80518),  # 15
        (6.893, 0.01, 1.514),
        (6.893, 2.298, 1.65844),
        (14.35, 1.676, None),
        (53.489, 1.0, 1.53048),
        (-132.762, d20, None),  # 20
        (10.338, 2.318, 1.58913),
        (-30.041, 0.4, 1.8061),
        (27.344, d23, None),
        (0.0, 0.6, 1.5168),
        (0.0, d25, None),  # 25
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
