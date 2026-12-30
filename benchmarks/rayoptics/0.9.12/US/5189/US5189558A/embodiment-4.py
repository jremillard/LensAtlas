"""Zoom lens, 10 elements, 6.49 to 48.89 mm, f/1.5 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d23
    1: (1.3, 16.688, 4.934, 3.66, 0.009749),
    2: (10.119, 7.869, 2.472, 6.123, 0.008778),
    3: (16.488, 1.5, 6.157, 2.437, 0.00854),
}

ASPHERES = {  # surface: K, A4, A6
    18: (0.0, -0.00039357, -4.0862e-07),
}  # fmt: skip


def rows(d5, d10, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (61.1461, 1.0, 1.80518),  # 1
        (25.5792, 5.2, 1.60311),
        (-82.8557, 0.15, None),
        (18.9721, 3.75, 1.60311),
        (50.8855, d5, None),  # 5
        (293.8083, 1.1026, 1.6968),
        (7.3631, 2.0, None),
        (-10.8606, 1.0, 1.6968),
        (9.0391, 2.4, 1.80518),
        (-479.7696, d10, None),  # 10
        (0.0, 1.5, None),
        (11.14, 4.2, 1.6968),
        (-43.831, 0.3, None),
        (8.2915, 2.4, 1.6968),
        (19.0091, 0.6044, None),  # 15
        (-27.4999, 1.2104, 1.80518),
        (7.3325, d17, None),
        (9.6114, 4.1, 1.56384),
        (-15.3541, d19, None),
        (0.0, 5.1, 1.54771),  # 20
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
        (0.0, d23, None),  # 23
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
