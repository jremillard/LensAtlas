"""Zoom lens, 8 elements, 28.7 to 81.5 mm, f/4.6 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d16
    1: (10.73, 5.874319),
    2: (3.12, 32.829889),
    3: (0.99, 54.26312),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 6.86249e-05, 7.80002e-07, -3.17809e-09, 2.64442e-11),
}  # fmt: skip


def rows(d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (15.307, 1.57, 1.658441),  # 1
        (50.054, 0.75, None),
        (-16.405, 1.5, 1.772499),
        (16.091, 0.44, None),
        (58.082, 2.63, 1.518229),  # 5
        (-14.069, 0.2, None),
        (25.215, 1.0, 1.834),
        (14.519, 2.02, 1.563839),
        (279.914, 1.08, None),
        (0.0, 1.0, None),  # 10
        (133.088, 2.2, 1.48749),
        (-12.536, d12, None),
        (-92.884, 2.34, 1.58306),
        (-50.55, 5.14, None),
        (-9.876, 1.2, 1.696797),  # 15
        (-52.645, d16, None),  # 16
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
