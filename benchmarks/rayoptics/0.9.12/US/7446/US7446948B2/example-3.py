"""Zoom lens, 3 elements, 3.6 to 7.2 mm, f/2.8 to 4.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (3.17, 0.21, 2.98),
    2: (1.36, 0.11, 4.89),
    3: (0.88, 0.15, 5.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.044751, 0.0044143, 0.00070371),
    2: (0.0, -0.054025, 0.0050229, 0.0019408),
    4: (-1.227, 0.0097027, 0.014144, 0.0),
    5: (0.0, 0.065584, -0.0040609, 0.0052558),
    7: (2.0411, -0.085633, 0.030959, -0.029048),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (170.653, 0.5, 1.52542),  # 1
        (2.807, d2, None),
        (0.0, 0.0, None),
        (1.898, 1.14, 1.58313),
        (-2.872, d5, None),  # 5
        (32.126, 0.5, 1.60687),
        (1.973, d7, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 9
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
