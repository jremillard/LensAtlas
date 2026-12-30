"""Zoom projection lens, 13 elements, 15.94 to 30.72 mm, f/2.29 to 3.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d9, d12, d23, d25
    1: (0.89, 2.44, 24.45, 34.0, 0.5006385),
    2: (5.6, 2.22, 11.42, 42.54, 0.4749332),
    3: (3.11, 2.12, 0.79, 55.76, 0.4622231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.984074, 3.59269e-05, -1.00683e-07, 1.34019e-09, -8.31337e-12, 2.70068e-14),
    18: (-0.0338644, 2.52021e-05, 1.42373e-08, -3.00217e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (171.995, 2.2, 1.48749),  # 1
        (-286.169, d2, None),
        (84.684, 2.0, 1.8061),
        (14.77, 7.45, None),
        (-21.609, 1.5, 1.8042),  # 5
        (399.999, 3.15, 1.80518),
        (-23.096, 1.6, None),
        (-13.365, 1.4, 1.8061),
        (-23.388, d9, None),
        (165.654, 4.49, 1.59551),  # 10
        (-16.689, 1.2, 1.8061),
        (-34.878, d12, None),
        (23.629, 5.87, 1.497),
        (-51.401, 3.26, None),
        (155.893, 2.0, 1.48749),  # 15
        (-234.303, 1.61, None),
        (-28.52, 2.0, 1.80139),
        (-75.991, 5.58, None),
        (-116.706, 4.44, 1.56732),
        (-24.06, 0.2, None),  # 20
        (400.0, 1.4, 1.801),
        (19.306, 7.53, 1.497),
        (-39.014, d23, None),
        (0.0, 3.0, 1.48745),
        (0.0, d25, None),  # 25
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
