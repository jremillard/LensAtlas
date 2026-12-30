"""Zoom lens, 13 elements, 16.48 to 33.95 mm, f/4.07 to 4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.83  # no value depends on it

POSITIONS = {  # d9, d15, d17, d24
    1: (36.4, 5.491, 2.3, 25.916871),
    2: (16.337, 5.3, 2.491, 33.963515),
    3: (3.395, 4.703, 3.087, 43.800315),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.5215e-05, -2.422e-08, 2.8219e-11, -1.956e-14, 5.59e-18),
    2: (-0.8006, 5.8285e-06, 2.3793e-08, -4.9708e-11, 1.1524e-13, 0.0),
    5: (-0.7179, 2.1334e-05, 1.2458e-08, -1.68e-10, 4.0809e-13, -5.8401e-16),
    13: (0.0, -8.6923e-06, -2.5058e-08, 1.166e-10, -5.788e-13, 0.0),
    16: (0.0, 1.0633e-05, -3.648e-08, 8.8691e-10, -1.1156e-11, 0.0),
    17: (0.0, -1.0859e-06, -7.5619e-08, 8.8706e-10, -1.1124e-11, 0.0),
    23: (0.0, 2.1652e-05, -5.8231e-07, 2.9815e-09, -1.2507e-11, 0.0),
    24: (0.0, 6.1977e-05, -4.6543e-07, 2.6378e-09, -7.1537e-12, 0.0),
}  # fmt: skip


def rows(d9, d15, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (1500.0, 2.8, 1.77173),  # 1
        (22.17, 7.193, None),
        (57.806, 1.3, 1.83945),
        (25.233, 0.15, 1.53699),
        (28.164, 9.466, None),  # 5
        (-63.675, 1.7, 1.80831),
        (-275.715, 0.5, None),
        (64.87, 4.067, 2.00912),
        (-187.494, d9, None),
        (-119.397, 1.7, 1.57124),  # 10
        (-49.774, 0.9, None),
        (0.0, 1.3, None),
        (24.504, 2.8, 1.74688),
        (14.347, 5.485, 1.49845),
        (188.879, d15, None),  # 15
        (46.745, 3.5, 1.48914),
        (-51.179, d17, None),
        (91.996, 1.113, 1.80831),
        (14.264, 3.433, 1.49845),
        (28.727, 0.85, None),  # 20
        (20.48, 6.509, 1.49845),
        (-23.194, 3.411, None),
        (-46.43, 1.68, 1.77767),
        (55.0, d24, None),  # 24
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
