"""Zoom lens, 5 elements, 6.2 to 17.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (27.096, 3.0, 1.090839),
    2: (12.747, 5.253, 1.091558),
    3: (1.667, 10.203, 1.094017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.9608e-05, 2.188e-06, -8.0228e-09, -7.6205e-10, 4.3686e-12),
    4: (0.0, -0.00015833, -6.5843e-07, 1.9636e-08, -1.7223e-09, -9.022e-12),
    8: (0.0, 0.0040439, 4.7048e-05, 1.3896e-06, 8.5541e-10, 6.5927e-12),
    9: (0.0, 0.0056004, 0.00027703, 3.855e-06, 1.5857e-09, 6.7739e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (65.392, 1.0, 1.61293),  # 1
        (6.877, 3.0, None),
        (29.403, 2.4, 1.84666),
        (208.263, d4, None),
        (0.0, 1.8, None),  # 5
        (4.249, 2.9, 1.618),
        (50.171, 1.5, None),
        (-4.854, 1.0, 1.84666),
        (-11.465, d9, None),
        (0.0, 4.3, 1.5168),  # 10
        (0.0, 2.5, None),
        (0.0, 1.2, 1.58913),
        (-14.286, d13, None),  # 13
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
