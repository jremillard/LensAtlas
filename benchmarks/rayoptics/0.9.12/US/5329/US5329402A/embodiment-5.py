"""Zoom lens, 9 elements, 24.7 to 48.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (21.3221, 39.126367),
    2: (9.1347, 49.411973),
    3: (0.9996, 62.891414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.3798e-06, -8.8883e-09, 1.3278e-10, -2.2943e-13),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (49.528, 1.8, 1.6516),  # 1
        (18.013, 6.0, None),
        (53.48, 1.8, 1.789),
        (21.021, 8.63, None),
        (28.412, 2.95, 1.73038),  # 5
        (50.2, d6, None),
        (22.967, 4.0, 1.66755),
        (-98.311, 2.8, None),
        (18.686, 3.0, 1.51835),
        (97.91, 1.1, None),  # 10
        (-45.477, 4.0, 1.86074),
        (21.162, 1.05, None),
        (125.41, 1.2, 1.80384),
        (14.2, 4.75, 1.62588),
        (-33.246, 0.1, None),  # 15
        (-107.722, 2.0, 1.62588),
        (-31.922, d17, None),  # 17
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
