"""Zoom lens, 7 elements, 5.8 to 16.24 mm, f/2.84 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d12, d16
    1: (15.519, 4.111, 2.51397),
    2: (6.092, 8.543, 2.513766),
    3: (1.883, 14.083, 2.51385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.6093, -1.8634e-05, -6.6441e-06, -4.9436e-07, 4.3915e-08),
    13: (53.8059, -0.0010402, 4.8931e-05, -2.9191e-06, 6.6651e-08),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (33.8416, 1.0, 1.8044),  # 1
        (10.7972, 1.6011, None),
        (879.053, 1.0, 1.51823),
        (8.4702, 1.3481, None),
        (9.9318, 2.0681, 1.80518),  # 5
        (21.0498, d6, None),
        (0.0, 0.4, None),
        (8.9099, 1.7263, 1.58313),
        (-22.9821, 0.1, None),
        (9.1096, 2.1307, 1.788),  # 10
        (-6.9597, 1.8562, 1.6727),
        (3.9539, d12, None),
        (-150.82, 2.3, 1.58313),
        (-7.8079, 0.1, None),
        (0.0, 2.17, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
