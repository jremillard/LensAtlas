"""Zoom lens for document scanners, 8 elements, 37.338 to 53.27 mm, f/5.54 to 6.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (21.412, 10.047, 17.7),
    2: (2.847, 5.802, 40.475),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (1.97457, 4.64835e-06, 8.16523e-09, -2.36852e-10),
    17: (0.339286, -3.59117e-07, -3.92157e-09, 7.22697e-11),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2410.96, 2.23, 1.834),  # 1
        (32.355, 6.47, None),
        (32.938, 3.21, 1.84666),
        (58.559, d4, None),
        (29.051, 5.39, 1.6968),  # 5
        (-145.181, 0.2, None),
        (18.701, 3.91, 1.60311),
        (37.349, 0.91, None),
        (-90.943, 4.8, 1.69895),
        (17.086, 1.98, None),  # 10
        (0.0, 1.77, None),
        (25.356, 4.61, 1.48749),
        (-41.637, d13, None),
        (-68.143, 6.23, 1.58306),
        (-38.232, 3.0, None),  # 15
        (-14.005, 4.7, 1.49171),
        (-32.658, 0.0, None),
        (0.0, 0.7, 1.51633),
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
print(json.dumps(out))
