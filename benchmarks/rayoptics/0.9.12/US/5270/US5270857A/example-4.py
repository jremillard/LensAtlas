"""Zoom lens, 9 elements, 36 to 77.4 mm, f/3.5 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (20.84, 4.52, 21.57843),
    2: (7.64, 2.23, 39.561742),
    3: (0.84, 2.74, 47.132035),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.202e-06, -4.505e-09, 5.615e-12),
    15: (0.0, -1.537e-05, 3.07e-07, -5.578e-09),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-196.77, 1.7, 1.6968),  # 1
        (20.73, 3.46, None),
        (24.02, 3.8, 1.72825),
        (55.05, d4, None),
        (27.98, 3.0, 1.6968),  # 5
        (-315.29, 0.27, None),
        (13.57, 3.2, 1.56965),
        (106.57, 0.52, None),
        (-108.6, 2.6, 1.80518),
        (12.98, 2.74, None),  # 10
        (31.0, 3.5, 1.66446),
        (-29.88, 1.2, None),
        (0.0, d13, None),
        (-899.57, 2.5, 1.5609),
        (-15.78, 1.63, None),  # 15
        (-13.1, 1.0, 1.8061),
        (33.08, 0.15, None),
        (34.12, 2.5, 1.58347),
        (555.62, d19, None),  # 19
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
