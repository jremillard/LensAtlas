"""Zoom lens, 4 elements, 36.1 to 101.51 mm, f/4.1 to 8.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d9
    1: (9.61, 17.57, 3.88, 7.05874),
    2: (9.55, 7.79, 3.98, 33.40744),
    3: (9.03, 2.81, 4.17, 69.10583),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.51e-05, -4.22e-07, -3.92e-09, -4.74e-12),
    4: (0.0, 1.95e-05, -9.05e-09, 0.0, 0.0),
    7: (0.0, -3.43e-05, 1.71e-08, -4.62e-10, -2.93e-12),
}  # fmt: skip


def rows(d2, d5, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (21.03, 1.5, 1.68893),  # 1
        (15.51, d2, None),
        (149.21, 3.0, 1.497),
        (-13.04, 1.0, None),
        (0.0, d5, None),  # 5
        (-67.52, 3.3, 1.54814),
        (-23.0, d7, None),
        (-14.18, 1.7, 1.7725),
        (1945.58, d9, None),  # 9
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
