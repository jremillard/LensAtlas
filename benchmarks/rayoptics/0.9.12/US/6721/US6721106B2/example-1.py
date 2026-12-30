"""Zoom lens, 8 elements, 4.45 to 12.7 mm, f/2.84 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d6, d15, d17, d19
    1: (3.275, 14.44, 1.283, 2.774, 1.20161),
    2: (6.628, 6.151, 8.292, 0.7, 1.204655),
    3: (5.0, 2.201, 13.78, 0.79, 1.207952),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00066858, -2.5227e-05, 4.1627e-07),
    4: (0.0, 0.00027983, -3.3808e-05, 4.3681e-07),
    15: (0.0, 0.0014395, 2.171e-05, 1.3202e-06),
    16: (0.0, -0.00039894, -4.1378e-05, 1.9806e-06),
    17: (0.0, 0.0002751, -4.6341e-05, 1.7216e-06),
}  # fmt: skip


def rows(d2, d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (18.401, 0.8, 1.54072),  # 1
        (5.94, d2, None),
        (-46.268, 0.8, 1.522),
        (7.744, 1.115, None),
        (10.618, 1.784, 1.84666),  # 5
        (29.518, d6, None),
        (0.0, 0.6, None),
        (10.096, 1.673, 1.7545),
        (35.493, 0.1, None),
        (6.646, 2.391, 1.7545),  # 10
        (42.505, 0.436, None),
        (372.791, 0.8, 1.84666),
        (5.188, 0.8, None),
        (6.476, 2.091, 1.522),
        (43.112, d15, None),  # 15
        (-50.0, 2.639, 1.7545),
        (-9.674, d17, None),
        (0.0, 2.0, 1.5168),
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
