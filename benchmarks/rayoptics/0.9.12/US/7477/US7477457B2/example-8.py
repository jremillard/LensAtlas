"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.03 to 4.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.72, 10.82, 2.75, 2.86),
    2: (5.02, 3.84, 8.31, 3.04),
    3: (13.27, 0.72, 9.95, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000211173, -8.21005e-06, 1.62208e-07, -1.25817e-09),
    6: (0.0, 0.00015526, 2.35459e-05, -1.47843e-06, 2.4034e-08),
    9: (13.988, -0.000246764, -3.00682e-06, 1.43307e-08, 0.0),
    11: (0.0, -0.000870152, 2.07452e-06, -2.51898e-06, 3.5205e-07),
    12: (0.0, 0.000543211, 1.77046e-05, -4.53251e-06, 5.84184e-07),
    16: (0.0, 1.55829e-05, 1.00684e-05, -3.25292e-07, 5.11814e-09),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (23.572, 0.81, 1.94595),  # 1
        (16.325, 0.19, None),
        (17.924, 3.08, 1.883),
        (481.04, d4, None),
        (-63.672, 0.82, 1.883),  # 5
        (6.059, 2.72, None),
        (-238.294, 1.87, 2.10227),
        (-19.462, 0.8, 1.883),
        (-90.854, d9, None),
        (0.0, 0.1, None),  # 10
        (5.548, 2.7, 1.58913),
        (-11.217, 0.1, None),
        (5.502, 1.39, 1.59201),
        (13.285, 0.8, 2.00069),
        (3.476, d15, None),  # 15
        (19.903, 2.07, 1.7433),
        (-26.017, d17, None),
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
