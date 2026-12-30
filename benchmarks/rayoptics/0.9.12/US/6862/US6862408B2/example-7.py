"""Zoom lens, 9 elements, 3.774 to 10.881 mm, f/2.97 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

POSITIONS = {  # d6, d14, d17
    1: (21.54, 1.2, 1.2),
    2: (9.26, 5.77, 1.1),
    3: (1.9, 11.87, 1.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.662, 3.24127e-06, -1.03867e-09, 1.21579e-09, -2.40782e-10),
    8: (-0.798, -9.6286e-05, 1.4238e-06, -2.2015e-07, 2.0882e-09),
}  # fmt: skip


def rows(d6, d14, d17):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (30.082, 1.4, 1.58913),  # 1
        (12.719, 3.66, None),
        (24.428, 1.5, 1.6935),
        (5.93, 3.42, None),
        (11.043, 2.93, 1.84666),  # 5
        (18.335, d6, None),
        (0.0, 1.6, None),
        (31.458, 1.31, 1.7725),
        (-40.051, 0.1, None),
        (6.689, 3.0, 1.79952),  # 10
        (1112.11, 0.75, 1.84666),
        (5.112, 1.98, None),
        (-105.042, 1.71, 1.6968),
        (-13.133, d14, None),
        (12.617, 3.04, 1.51633),  # 15
        (-15.1, 0.8, 1.78472),
        (-24.333, d17, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.44, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.7, 1.51633),
        (0.0, 1.2, None),  # 22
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
