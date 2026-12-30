"""Zoom lens, 6 elements, 4.11 to 11.72 mm, f/2.86 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d6, d10, d12
    1: (1.1, 6.6, 1.8, 1.7),
    2: (2.37, 3.11, 4.43, 1.28),
    3: (1.1, 0.6, 8.7, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0008363, 3.453e-07, 7.367e-08, 0.0),
    4: (0.0, 0.0005488, -3.692e-05, 7.064e-06, -3.573e-07),
    5: (0.0, 0.0008772, -5.95e-05, 1.73e-05, -1.696e-06),
    7: (0.0, -0.002744, 0.0003004, -6.634e-05, 6.312e-05),
    8: (0.0, 0.01534, -0.002012, 0.0006211, 0.0),
    10: (0.0, -0.01993, 0.002943, -0.001475, 4.886e-05),
    12: (0.0, 0.006813, 7.423e-05, -5.449e-05, 5.454e-06),
}  # fmt: skip


def rows(d4, d6, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-7.593, 6.6, 1.607),  # 1
        (0.0, 0.2, None),
        (10.709, 1.36, 1.607),
        (-20.138, d4, None),
        (-8.544, 0.5, 1.53),  # 5
        (12.851, d6, None),
        (2.942, 1.4, 1.583),
        (-5.284, 0.4, None),
        (8.138, 1.32, 1.821),
        (1.853, d10, None),  # 10
        (-27.494, 1.51, 1.53),
        (-3.489, d12, None),
        (0.0, 0.5, 1.517),
        (0.0, 0.5, None),  # 14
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
