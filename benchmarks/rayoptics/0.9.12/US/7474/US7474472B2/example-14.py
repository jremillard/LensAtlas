"""Zoom lens, 7 elements, 8.14 to 23.45 mm, f/1.86 to 3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d12, d14
    1: (20.49, 4.12, 1.11, 3.67),
    2: (6.87, 3.63, 7.4, 1.8),
    3: (5.23, 17.92, 5.08, 0.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.134, 2.47196e-07, 2.34297e-07, 0.0, 0.0),
    2: (-1.454, 1.35646e-05, -1.44746e-07, 6.88829e-09, 0.0),
    3: (-0.093, 3.65504e-05, -1.10311e-07, -4.25458e-08, 2.18338e-10),
    4: (-18.402, 3.23935e-05, -6.55955e-07, -3.93067e-08, 4.20213e-10),
    7: (0.004, 0.000146877, 8.79444e-06, 1.86813e-07, 8.06203e-09),
    11: (-12.098, -0.00013766, 1.15212e-06, -2.15963e-07, 0.0),
    12: (-0.296, -5.40491e-05, -2.16122e-06, -3.79109e-08, -2.42168e-09),
    13: (-5.302, -0.000355522, 2.30162e-05, 0.0, 0.0),
    14: (0.0, 0.0, 2.63358e-05, 1.38995e-08, 0.0),
}  # fmt: skip


def rows(d2, d8, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-28.621, 0.9, 1.43875),  # 1
        (13.27, d2, None),
        (18.91, 1.83, 1.76802),
        (-52.548, 0.1, None),
        (7.084, 2.9, 1.883),  # 5
        (27.98, 0.55, 1.83918),
        (5.338, 1.72, None),
        (0.0, d8, None),
        (-7.79, 0.8, 1.92286),
        (-11.396, 0.15, None),  # 10
        (60.657, 2.34, 1.76802),
        (-11.972, d12, None),
        (-26.874, 1.0, 1.6935),
        (-17.612, d14, None),
        (0.0, 0.74, 1.54771),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.3, None),  # 18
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
