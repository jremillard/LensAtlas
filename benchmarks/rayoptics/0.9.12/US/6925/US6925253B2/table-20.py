"""Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.75-4.95, table 20. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (18.44, 4.384, 1.007, 2.512435),
    2: (7.518, 9.565, 1.007, 2.512871),
    3: (1.213, 18.539, 1.007, 2.513536),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.379249, -0.000322644, -7.65536e-06, 2.11381e-07, -8.71533e-09),
    8: (-0.168387, -7.43394e-05, 1.92885e-06, -3.03006e-07, 1.11126e-08),
    14: (0.0, 0.000323678, -1.82572e-07, 1.89247e-06, -1.27875e-07),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (17.699, 1.27, 1.7725),  # 1
        (6.11, 2.591, None),
        (29.594, 1.15, 1.60602),
        (9.474, 2.875, None),
        (14.979, 2.146, 1.74077),  # 5
        (56.178, d6, None),
        (0.0, 1.5, None),
        (9.513, 2.24, 1.66549),
        (-1034.853, 1.634, None),
        (8.973, 2.2, 1.6968),  # 10
        (84.439, 0.98, 1.80518),
        (5.875, 0.77, None),
        (18.554, 2.0, 1.60602),
        (1430.966, d14, None),
        (33.298, 0.6, 1.69895),  # 15
        (18.15, 1.9, 1.6968),
        (-33.298, d17, None),
        (0.0, 2.22, 1.5168),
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
