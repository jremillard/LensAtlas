"""Video lens, 10 elements, 1 to 7.6 mm, f/1.8 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.14, 2.4, 1.0, 0.7477005),
    2: (1.51, 1.03, 0.4, 1.344834),
    3: (2.32, 0.22, 1.0, 0.7394953),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0356869, -0.00590038, -0.00352625),
    17: (0.0, -0.0194325, 0.00479339, -0.119216),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (5.6144, 0.157, 1.80518),  # 1
        (2.9617, 0.8477, 1.56384),
        (-10.6757, 0.0314, None),
        (2.3026, 0.3061, 1.6968),
        (3.6017, d5, None),  # 5
        (2.8047, 0.0785, 1.883),
        (0.9418, 0.5207, None),
        (-1.077, 0.0785, 1.51633),
        (1.4881, 0.2826, 1.84666),
        (7.7008, d10, None),  # 10
        (0.0, 0.1884, None),
        (1.89563, 0.471, 1.58313),
        (-8.0704, d13, None),
        (2.1974, 0.0785, 1.84666),
        (1.0608, 0.0408, None),  # 15
        (1.2237, 0.5808, 1.58313),
        (-2.75943, 0.7378, None),
        (0.0, 0.832, 1.51633),
        (0.0, d19, None),  # 19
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
