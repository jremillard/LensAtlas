"""Zoom lens, 8 elements, 1 to 2 mm, f/2.79 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d14, d16, d18
    1: (1.15, 0.63, 0.69, 0.67, 0.159973),
    2: (0.51, 0.42, 1.45, 0.51, 0.165566),
    3: (0.34, 0.02, 2.28, 0.35, 0.156292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.1008, -0.0456168, -0.0464309, -0.0434339),
    8: (0.0, -0.040405, 0.0118055, 0.0, 0.0),
    15: (0.0, -0.0450357, 0.0894264, -0.168278, 0.126814),
}  # fmt: skip


def rows(d6, d7, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (7.625, 0.21, 1.6747),  # 1
        (1.025, 0.19, None),
        (3.345, 0.1, 1.72825),
        (1.369, 0.16, None),
        (1.608, 0.24, 1.84666),  # 5
        (7.128, d6, None),
        (0.0, d7, None),
        (1.053, 0.38, 1.6935),
        (-4.113, 0.03, None),
        (-1.721, 0.14, 1.51633),  # 10
        (1.016, 0.13, None),
        (8.778, 0.08, 1.84666),
        (0.986, 0.35, 1.772499),
        (-1.696, d14, None),
        (2.569, 0.25, 1.58313),  # 15
        (-15.873, d16, None),
        (0.0, 0.48, 1.51633),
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
