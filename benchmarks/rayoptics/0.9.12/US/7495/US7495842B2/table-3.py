"""Zoom projection lens, 13 elements, 15.89 to 30.71 mm, f/2.29 to 3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d11, d23, d25
    1: (1.05, 24.74, 34.7, 0.4932824),
    2: (5.13, 8.95, 46.4, 0.4991925),
    3: (1.63, 1.07, 57.79, 0.4881572),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-40.523, 4.15298e-05, -1.11255e-07, 5.9425e-10, -1.91685e-12, 3.39854e-15),
    18: (-23.3484, 2.7898e-05, 1.99246e-08, -6.61347e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (168.06, 2.5, 1.5168),  # 1
        (-347.731, d2, None),
        (72.595, 2.0, 1.8061),
        (14.002, 5.4, None),
        (-59.301, 2.2, 1.7725),  # 5
        (27.37, 5.14, 1.71736),
        (-42.288, 3.37, None),
        (-14.769, 5.02, 1.8042),
        (-34.236, 0.2, None),
        (430.013, 2.81, 1.72342),  # 10
        (-54.157, d11, None),
        (26.18, 6.02, 1.497),
        (-102.97, 0.49, None),
        (38.129, 3.15, 1.497),
        (175.97, 5.59, None),  # 15
        (-32.924, 1.01, 1.8042),
        (22.036, 4.75, 1.58313),
        (-116.732, 0.63, None),
        (37.434, 6.19, 1.58913),
        (-27.472, 0.2, None),  # 20
        (-126.349, 1.2, 1.8042),
        (19.999, 7.97, 1.48749),
        (-31.455, d23, None),
        (0.0, 3.0, 1.48745),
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
