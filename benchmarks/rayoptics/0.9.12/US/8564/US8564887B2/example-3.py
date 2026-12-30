"""Zoom lens, 8 elements, 2.7 to 8.06 mm, f/1.1 to 1.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.13  # no value depends on it

POSITIONS = {  # d6, d7, d15, d17, d19
    1: (34.92, 7.27, 3.35, 2.8, 1.19486),
    2: (11.61, 4.23, 3.03, 6.16, 1.18592),
    3: (5.69, 1.2, 2.71, 9.51, 1.18171),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-3.50735, -1.89089e-05, -1.80705e-08, -7.12567e-09, -5.16441e-11),
    9: (0.0, 0.000105137, 4.12833e-07, -8.15268e-09, 0.0),
}  # fmt: skip


def rows(d6, d7, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (36.808, 1.5, 1.883),  # 1
        (10.784, 7.07, None),
        (-35.099, 1.01, 1.60311),
        (16.306, 3.29, None),
        (25.994, 2.0, 1.94595),  # 5
        (69.028, d6, None),
        (0.0, d7, None),
        (21.089, 2.88, 1.6935),
        (-86.231, 0.23, None),
        (16.497, 4.38, 1.497),  # 10
        (-24.264, 0.4, None),
        (65.251, 2.31, 1.48749),
        (-22.793, 0.2, None),
        (17.198, 0.9, 1.94595),
        (7.274, d15, None),  # 15
        (23.266, 2.22, 1.8061),
        (829.165, d17, None),
        (0.0, 2.0, 1.544),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
