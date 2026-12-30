"""Zoom lens, 7 elements, 32.501 to 61.215 mm, f/3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.5146, 9.868, 8.233893),
    2: (3.4586, 7.7135, 12.252107),
    3: (5.8346, 4.222, 22.129844),
    4: (7.0978, 2.2718, 30.513431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.292, 4.4948e-05, 8.10133e-08, -1.19523e-09, 4.15271e-12),
    11: (-0.0722, 3.48076e-05, 8.51815e-08, -6.72791e-10, 3.91672e-12),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-25.7525, 1.136, 1.834),  # 1
        (-45.0155, 0.126, None),
        (21.8849, 5.049, 1.48749),
        (-44.1037, d4, None),
        (0.0, 2.524, None),  # 5
        (-15.5003, 2.651, 1.62041),
        (-33.75, 2.84, None),
        (40.4452, 1.01, 1.7552),
        (16.4018, 4.733, 1.6935),
        (-20.9607, d10, None),  # 10
        (-33.431, 2.524, 1.80518),
        (-29.6758, 2.777, None),
        (-14.6741, 1.136, 1.6516),
        (140.6212, d14, None),  # 14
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
