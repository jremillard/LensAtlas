"""Zoom lens for video cameras, 10 elements, 5.1 to 48.7 mm, f/2.54 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19
    1: (0.5, 9.91, 5.43, 4.129577),
    2: (10.75, 4.22, 5.73, 8.175311),
    3: (17.4, 0.1, 6.85, 11.66784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 0.000348396, -5.01115e-06, 3.25987e-07, -1.00002e-08, 1.49735e-10),
    12: (0.0, -0.000431369, -5.88931e-06, -2.7622e-07, -1.5291e-08, -8.02704e-10),
    13: (0.0, 0.000458274, -3.71803e-06, -1.61314e-07, -1.21915e-08, -2.76871e-10),
    18: (0.0, -0.00235216, -0.000116054, 3.75885e-06, -7.41101e-07, 1.09257e-08),
    19: (0.0, -0.00189209, -2.32398e-05, -3.46526e-06, 3.73703e-07, -1.39853e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (39.059, 0.6, 1.7985),  # 1
        (22.737, 2.77, 1.606702),
        (-419.738, 0.1, None),
        (20.512, 1.85, 1.533514),
        (58.529, d5, None),  # 5
        (52.394, 0.6, 1.507482),
        (5.322, 4.19, None),
        (-5.595, 0.6, 1.753925),
        (12.917, 1.09, 1.825096),
        (-23.539, d10, None),  # 10
        (0.0, 0.1, None),
        (5.654, 1.68, 1.67839),
        (-41.032, 0.65, None),
        (22.164, 0.67, 1.848015),
        (4.767, 0.16, None),  # 15
        (5.144, 1.75, 1.48749),
        (-13.551, d17, None),
        (-27.889, 2.0, 1.7545),
        (-27.895, d19, None),  # 19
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
