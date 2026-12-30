"""Zoom lens, 9 elements, 8.76 to 65.96 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (1.0, 15.916, 6.391, 7.067, 0.0099588),
    2: (9.497, 7.42, 3.5, 9.958, 0.009293712),
    3: (15.916, 1.0, 11.458, 2.0, 0.01085851),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00025435, -1.44404e-06, -4.6594e-08),
    16: (0.0, -0.00022509, 3.53e-06, -9.1309e-08),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (51.4795, 1.0, 1.80518),  # 1
        (23.9639, 5.6, 1.60311),
        (-71.1147, 0.15, None),
        (17.8414, 3.8, 1.60311),
        (33.3216, d5, None),  # 5
        (37.2001, 1.1026, 1.6968),
        (7.334, 2.0, None),
        (-10.3299, 1.0, 1.6968),
        (9.5724, 2.0, 1.80518),
        (469.3178, d10, None),  # 10
        (0.0, 1.5, None),
        (7.9854, 3.5, 1.6968),
        (-37.1999, 1.8644, None),
        (42.6275, 1.2104, 1.80518),
        (6.7517, d15, None),  # 15
        (10.1365, 3.3, 1.56384),
        (-33.5763, d17, None),
        (0.0, 5.1, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),  # 20
        (0.0, d21, None),  # 21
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
