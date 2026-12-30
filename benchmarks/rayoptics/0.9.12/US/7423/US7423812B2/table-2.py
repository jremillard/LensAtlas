"""Zoom projection lens, 13 elements, 15.91 to 30.79 mm, f/2.29 to 3.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d13, d22, d26
    1: (28.16, 34.01, 0.5108281),
    2: (12.2, 44.05, 0.5184998),
    3: (0.79, 57.98, 0.5095535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.19246, 4.57553e-05, -9.29529e-08, 1.32572e-09, -8.42886e-12, 2.98603e-14),
    17: (0.0, 2.08086e-05, 1.38707e-08, -1.31164e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (57.137, 2.0, 1.80139),  # 1
        (14.324, 5.72, None),
        (-33.506, 1.92, 1.8042),
        (41.267, 5.14, 1.58144),
        (-17.093, 0.99, None),  # 5
        (-13.995, 1.4, 1.8042),
        (-49.011, 0.2, None),
        (486.144, 2.93, 1.80518),
        (-30.457, 3.26, None),
        (-16.346, 1.4, 1.7495),  # 10
        (-27.672, 0.2, None),
        (-180.006, 2.81, 1.48749),
        (-30.68, d13, None),
        (27.487, 5.17, 1.56907),
        (-72.005, 8.74, None),  # 15
        (-32.214, 2.0, 1.80486),
        (-69.728, 7.08, None),
        (-248.112, 5.94, 1.69895),
        (-28.665, 0.2, None),
        (162.985, 1.2, 1.8061),  # 20
        (18.495, 6.62, 1.497),
        (-66.141, d22, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48736),  # 25
        (0.0, d26, None),  # 26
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
