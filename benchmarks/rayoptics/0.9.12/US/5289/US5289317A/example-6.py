"""Zoom lens, 8 elements, 28.8 to 78 mm, f/3.6 to 8.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (10.5, 12.7, 8.085425),
    2: (5.75, 4.09, 33.60426),
    3: (1.0, 2.5, 52.06831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -2.34e-07, -1.07e-07, 1.78e-09, -1.58e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-71.65, 1.7, 1.7725),  # 1
        (18.3, 2.65, None),
        (22.2, 4.64, 1.68893),
        (171.88, d4, None),
        (49.94, 3.0, 1.51633),  # 5
        (-43.75, 0.15, None),
        (14.25, 3.08, 1.56384),
        (235.18, 0.45, None),
        (-46.18, 5.03, 1.80518),
        (15.53, 0.31, None),  # 10
        (26.56, 3.3, 1.6668),
        (-23.33, 1.0, None),
        (0.0, d13, None),
        (-39.19, 3.16, 1.585),
        (-17.18, 3.71, None),  # 15
        (-12.98, 1.5, 1.7725),
        (-146.58, d17, None),  # 17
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
