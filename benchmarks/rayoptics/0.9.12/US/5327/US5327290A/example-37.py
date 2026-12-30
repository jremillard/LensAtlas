"""Zoom lens, 4 elements, 39.3 to 77.6 mm, f/3.6 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (10.8, 11.638352),
    2: (4.935, 31.37967),
    3: (2.195, 49.566079),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.08448, -7.4248e-05, -4.777e-07, -1.1202e-08, 2.0401e-10, -3.8182e-12),
    4: (0.6521, 3.6959e-05, 3.6908e-07, 5.3794e-09, 2.5381e-11, -7.4858e-15),
    5: (-0.02221, 7.1668e-05, 2.8865e-08, 6.0884e-09, -6.4522e-11, 6.0779e-14),
    6: (-0.00798, 2.1076e-05, 7.3683e-08, 8.7149e-12, -9.5783e-13, -1.2345e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (20.501, 4.0, 1.84666),  # 1
        (13.309, 4.331, None),
        (49.305, 4.523, 1.5168),
        (-11.675, d4, None),
        (-28.492, 3.134, 1.5834),  # 5
        (-23.938, 5.963, None),
        (-11.057, 1.044, 1.7425),
        (-31.509, d8, None),  # 8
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
