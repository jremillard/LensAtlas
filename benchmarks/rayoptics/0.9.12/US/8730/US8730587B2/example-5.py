"""Zoom lens, 13 elements, 4.00461 to 46.2592 mm, f/1.8421 to 2.8656. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d12, d17, d22
    1: (0.7, 32.484, 16.3072, 2.7358),
    2: (20.61039, 12.60361, 10.74364, 8.26236),
    3: (31.584, 1.6, 5.52358, 13.51942),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00044787, 7.3678e-06, -4.4682e-08),
    9: (0.0, -0.00070011, 8.7587e-06, -1.1554e-07),
    14: (0.0, -8.4732e-05, 4.6644e-08, 0.0),
    15: (0.0, 7.4993e-05, 0.0, 0.0),
    23: (0.0, -0.00050232, 8.8113e-06, 6.2288e-08),
    24: (0.0, -1.0619e-05, 5.5555e-06, 1.64e-07),
}  # fmt: skip


def rows(d5, d12, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (57.812, 1.1, 1.84666),  # 1
        (34.286, 9.0, 1.48749),
        (672.762, 0.15, None),
        (33.494, 5.15, 1.72916),
        (99.736, d5, None),  # 5
        (401.887, 1.1, 1.72916),
        (7.128, 4.28, None),
        (43.0, 1.1, 1.53368),
        (17.6153, 1.67, None),
        (-16.79, 0.85, 1.63854),  # 10
        (104.607, 2.2, 1.94595),
        (-30.722, d12, None),
        (0.0, 0.7, None),
        (13.2039, 3.2, 1.53368),
        (-19.6413, 0.15, None),  # 15
        (99.929, 0.7, 1.84666),
        (18.749, d17, None),
        (20.538, 3.4, 1.72342),
        (-34.244, 0.15, None),
        (16.119, 3.8, 1.58313),  # 20
        (-16.119, 0.7, 1.80518),
        (15.861, d22, None),
        (-100.0, 1.6, 1.53368),
        (-13.9435, 2.7, None),
        (0.0, 1.0, 1.51633),  # 25
        (0.0, 0.3, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.533, None),  # 28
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
