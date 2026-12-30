"""Zoom lens, 8 elements, 2.94 to 7.64 mm, f/1 to 1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (10.23, 7.91, 1.0, 4.071158),
    2: (1.88, 0.7, 8.21, 4.062019),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-0.152, -0.0002310907, 0.0002275012, -7.438302e-05, 7.099849e-06, 2.000679e-06, -1.989522e-07, -1.7456e-08, -8.997591e-10),
    12: (0.0, -0.0002955954, 0.001114541, -0.0002002991, 3.612408e-05, 1.808953e-06, -5.769186e-07, -4.19317e-08, 3.45247e-09),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (22.133, 0.75, 1.83481),  # 1
        (9.805, 0.649, None),
        (12.012, 0.7, 1.83481),
        (6.059, 4.356, None),
        (-10.465, 0.937, 1.69895),  # 5
        (11.461, 3.132, 1.92286),
        (-45.315, d7, None),
        (0.0, d8, None),
        (11.483, 4.281, 1.62041),
        (-741.726, 0.109, None),  # 10
        (9.777, 3.277, 1.497),
        (0.0, 0.571, None),
        (51.363, 0.75, 1.92286),
        (9.948, 0.678, None),
        (14.31, 3.994, 1.58913),  # 15
        (-12.079, d16, None),
        (0.0, 4.0, 1.51633),
        (0.0, d18, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
