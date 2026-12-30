"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.1 to 4.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.72, 11.01, 2.77, 2.83),
    2: (5.21, 3.94, 8.18, 3.0),
    3: (13.32, 0.73, 10.05, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000201152, -5.53549e-06, 1.09307e-07, -9.22389e-10),
    6: (0.0, 0.000124289, 2.52204e-05, -1.55015e-06, 3.87174e-08),
    9: (15.88, -0.000256363, 3.83459e-07, -1.74921e-07, 0.0),
    11: (0.0, -0.000956239, -9.52999e-06, -3.92591e-07, 1.39818e-07),
    12: (0.0, 0.000488481, -6.29539e-06, 4.03797e-07, 1.15552e-07),
    16: (0.0, 3.7425e-05, 1.03247e-05, -3.4363e-07, 5.32503e-09),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (25.173, 0.8, 1.92286),  # 1
        (16.537, 0.2, None),
        (18.252, 3.06, 1.883),
        (-4161.584, d4, None),
        (-44.093, 0.8, 1.83481),  # 5
        (6.129, 2.67, None),
        (-897.611, 1.86, 1.92286),
        (-16.194, 0.68, 1.83481),
        (-75.584, d9, None),
        (0.0, 0.1, None),  # 10
        (5.515, 2.7, 1.58913),
        (-10.975, 0.1, None),
        (5.494, 1.36, 1.59201),
        (12.85, 0.8, 2.00069),
        (3.429, d15, None),  # 15
        (19.614, 2.07, 1.7433),
        (-27.158, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.36, None),  # 21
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
