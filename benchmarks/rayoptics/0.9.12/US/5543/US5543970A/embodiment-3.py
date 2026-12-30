"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.22 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (29.456, 2.3, 6.1, 5.0, 9.046219),
    2: (14.2, 17.556, 3.211, 7.889, 9.050051),
    3: (2.0, 29.756, 5.792, 5.308, 9.050619),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 0.00011251, -3.2466e-07, -1.2421e-09),
    10: (0.0, -1.413e-05, -4.3112e-08, -4.1377e-10),
    14: (0.0, -0.00010531, 2.1219e-07, 5.501e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.75, 1.5, 1.84666),  # 1
        (20.177, 1.4, None),
        (21.464, 5.3, 1.713),
        (1619.643, d4, None),
        (-36.117, 1.1, 1.7725),  # 5
        (9.342, 3.2, None),
        (15.199, 2.0, 1.84666),
        (28.26, d8, None),
        (0.0, d9, None),
        (17.459, 4.6, 1.7725),  # 10
        (-46.108, 5.3, None),
        (-18.252, 2.3, 1.84666),
        (20.422, 1.8, None),
        (19.7, 4.8, 1.713),
        (-16.077, d15, None),  # 15
        (0.0, 5.0, 1.5168),
        (0.0, d17, None),  # 17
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
