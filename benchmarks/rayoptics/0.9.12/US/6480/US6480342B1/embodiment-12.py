"""Zoom lens, 6 elements, 39.32 to 111.114 mm, f/4.76 to 11.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (13.18, 9.9),
    2: (6.8, 30.43),
    3: (2.03, 73.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (69.088, 3.91897e-05, 7.91371e-07, -5.3086e-08, 1.81211e-09, -2.68485e-11),
    8: (-98.217, 2.97785e-05, 2.24204e-07, 1.98202e-08, -3.37356e-10, 2.03373e-12),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (59.331, 1.5, 1.8061),  # 1
        (57.811, 3.68, None),
        (148.429, 1.4, 1.69895),
        (21.544, 2.2, None),
        (31.905, 4.14, 1.53996),  # 5
        (-12.58, 1.0, None),
        (0.0, d7, None),
        (-68.507, 2.0, 1.52542),
        (-143.54, 0.55, None),
        (208.373, 2.94, 1.58144),  # 10
        (-57.945, 4.12, None),
        (-10.79, 1.4, 1.6968),
        (-53.119, d13, None),  # 13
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
