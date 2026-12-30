"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.54 to 5.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (25.39, 3.37, 1.55, 1.00287),
    2: (6.37, 12.55, 3.26, 1.006933),
    3: (1.2, 27.72, 4.81, 1.005603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00025033, 3.1022e-06, -2.1255e-07, 1.7398e-09),
    3: (0.0455, -2.3766e-05, 1.1714e-06, -6.1239e-08, 4.2828e-10),
    6: (-14.9562, 0.00097047, -1.9353e-05, 9.3475e-07, 1.366e-08),
    7: (-0.1019, 0.00029948, 8.8986e-06, -1.225e-07, 4.7922e-08),
    13: (0.0, -0.001208, 5.6796e-05, -5.6965e-07, 6.8543e-09),
    14: (0.0, -0.0016435, 8.9772e-05, -1.7621e-06, 3.3608e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-56.4648, 1.1, 1.768),  # 1
        (7.6031, 2.5, None),
        (14.2915, 2.1285, 1.82114),
        (49.6825, d4, None),
        (0.0, 0.8, None),  # 5
        (13.4092, 1.7637, 1.6935),
        (-87.1251, 0.1, None),
        (6.3794, 2.45, 1.48749),
        (21.2955, 2.6439, 1.84666),
        (4.9368, 2.5923, None),  # 10
        (12.001, 2.9, 1.8061),
        (25.7249, d12, None),
        (20.409, 2.235, 1.58313),
        (-97.3305, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
