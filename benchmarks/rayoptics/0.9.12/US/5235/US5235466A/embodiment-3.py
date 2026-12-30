"""Zoom lens, 10 elements, 6.179 to 59.83 mm, f/1.65 to 2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d18, d21
    1: (1.0, 20.353, 8.197, 2.019, 0.7966),
    2: (14.96, 6.393, 3.166, 7.05, 0.7381),
    3: (18.678, 2.675, 6.461, 3.756, 0.586),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (1.7654, -1.68283e-05, -5.2752e-07, 1.57683e-08, 1.96428e-10, -1.275e-11, 5.96697e-14),
    12: (-23.2064, 8.06109e-05, -4.63027e-08, 1.72456e-08, -1.29546e-10, 2.62129e-12, -1.39227e-13),
    18: (-0.66627, 0.000114311, -4.37988e-08, -3.28207e-09, 1.69368e-10, -7.82685e-13, -2.30831e-14),
}  # fmt: skip


def rows(d5, d10, d12, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (36.229, 1.0, 1.80518),  # 1
        (20.006, 6.8, 1.58913),
        (-82.73, 0.15, None),
        (18.494, 2.2, 1.6779),
        (26.387, d5, None),  # 5
        (26.387, 0.7, 1.7725),
        (7.456, 2.9, None),
        (-9.196, 0.7, 1.7725),
        (7.454, 2.9, 1.84666),
        (-719.037, d10, None),  # 10
        (15.988, 3.0, 1.51565),
        (-52.336, d12, None),
        (-12.188, 0.7, 1.84666),
        (-52.923, 0.15, None),
        (54.8, 3.0, 1.51633),  # 15
        (-14.606, 0.15, None),
        (29.447, 3.1, 1.51565),
        (-16.291, d18, None),
        (0.0, 20.0, 1.58913),
        (0.0, 3.4, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
