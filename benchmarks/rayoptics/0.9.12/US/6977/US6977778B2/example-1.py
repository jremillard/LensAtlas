"""Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.83-4.9, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (18.953, 4.182, 2.253, 1.076972),
    2: (7.49, 8.5, 1.843, 1.07738),
    3: (1.162, 15.731, 0.448, 1.080153),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00027591991, -6.4950482e-06, 5.4269906e-08, -1.1988656e-11),
    2: (0.0, 9.6674742e-06, -7.4344148e-06, -2.1624316e-07, 0.0),
    10: (0.0, -0.00088845699, -7.3338461e-05, -8.4030691e-06, 0.0),
    11: (0.0, 0.0015840302, -5.1100785e-05, -1.0257398e-05, 0.0),
    12: (0.0, -9.9503991e-05, 5.1667889e-06, -4.6404411e-07, 0.0),
    13: (0.0, 0.00022481787, -5.222115e-05, 3.1075493e-06, -8.4711411e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-49.811, 1.8, 1.53048),  # 1
        (6.592, 3.8, None),
        (12.026, 2.4, 1.76182),
        (22.385, d4, None),
        (0.0, 0.921, None),  # 5
        (6.748, 3.5, 1.8042),
        (-14.297, 0.01, 1.514),
        (-14.297, 1.373, 1.76182),
        (7.648, 0.9, None),
        (5.044, 2.0, 1.53048),  # 10
        (5.901, d11, None),
        (18.125, 2.7, 1.53048),
        (-25.829, d13, None),
        (0.0, 1.0, 1.54426),
        (0.0, d15, None),  # 15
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
