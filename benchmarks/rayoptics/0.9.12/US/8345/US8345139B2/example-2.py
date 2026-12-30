"""Viewfinder eyepiece, 3 elements, 24.16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d7
    1: (12.19, 20.4),
    2: (15.6, 17.0),
    3: (16.75, 15.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.74842, 1.34893e-05, 5.02489e-08, 8.30892e-11),
    7: (2.30404, 5.59243e-05, -2.30758e-07, 2.88047e-09),
}  # fmt: skip


def rows(d1, d7):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (12.34, 7.2, 1.49171),
        (101.106, 3.5, None),
        (33.24, 1.3, 1.84666),
        (16.376, 2.6, None),  # 5
        (23.42, 7.7, 1.49171),
        (-23.295, d7, None),
        (0.0, 0.0, None),  # 8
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
