"""Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.75-4.93, table 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (16.998, 4.65, 1.2, 2.424308),
    2: (6.722, 9.969, 1.278, 2.391706),
    3: (0.8, 19.257, 1.365, 2.356138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.689155, -0.000385337, -1.18548e-05, 3.3709e-07, -1.71152e-08),
    8: (-0.275623, -9.39764e-05, 6.06321e-07, -1.07678e-07, 1.37704e-09),
    13: (0.0, -3.98965e-05, 1.914e-06, -4.94309e-07, 6.45013e-08),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (17.504, 1.2, 1.7725),  # 1
        (5.605, 2.232, None),
        (24.225, 1.1, 1.60602),
        (9.563, 2.361, None),
        (14.726, 2.2, 1.74077),  # 5
        (63.688, d6, None),
        (0.0, 1.5, None),
        (8.944, 2.0, 1.66549),
        (0.0, 1.252, None),
        (10.015, 2.227, 1.6968),  # 10
        (37.148, 0.98, 1.80518),
        (5.577, 1.016, None),
        (18.019, 1.8, 1.60602),
        (-38.568, d14, None),
        (22.249, 0.6, 1.69895),  # 15
        (11.476, 1.9, 1.6968),
        (-91.91, d17, None),
        (0.0, 2.26, 1.5168),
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
