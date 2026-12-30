"""Zoom lens, 5 elements, 20.6 to 48.7 mm, f/5.75 to 8.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (7.266, 5.520966),
    2: (3.428, 16.74066),
    3: (0.9, 34.232697),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00065539, 1.3443e-05, -1.1851e-06, 1.4391e-07, -6.1735e-09, 0.0),
    2: (0.0, 0.0011815, 1.9538e-05, 1.1506e-06, 4.9642e-08, -3.6184e-09, 0.0),
    7: (0.0, 0.00018176, 1.0038e-06, -5.0882e-07, 6.3615e-08, -2.043e-09, 0.0),
    8: (0.0, 0.00012704, -3.5933e-06, 7.7203e-07, -3.5793e-08, 6.5063e-10, -4.0251e-12),
    9: (0.0, -9.8152e-05, -1.1394e-07, 3.9404e-07, -1.6456e-08, 2.1391e-10, -7.8179e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-189.296, 1.4, 1.84506),  # 1
        (122.975, 2.0, None),
        (0.0, 1.5, None),
        (-10.0, 1.082, 1.80518),
        (-11.639, 0.1, None),  # 5
        (217.658, 2.6, 1.48749),
        (-6.585, d7, None),
        (-37.34, 2.5, 1.5251),
        (-20.603, 3.639, None),
        (-7.727, 0.8, 1.757),  # 10
        (-42.292, d11, None),  # 11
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
