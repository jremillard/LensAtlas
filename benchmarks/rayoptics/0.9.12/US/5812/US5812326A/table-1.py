"""Projection lens, 6 elements, 66.766 to 67.76 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (31.37, 107.85, 0.0),
    2: (32.47, 105.06, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.68008e-06, -4.5337e-10, 3.8916e-14, 3.4661e-18),
    2: (0.0, 1.43764e-06, 4.5771e-10, -3.3399e-13, -7.208e-17),
    8: (0.0, -7.5045e-07, 7.8154e-11, 9.2553e-15, 9.6013e-19),
    9: (0.0, 3.49218e-07, -6.5679e-11, 6.2783e-14, 1.7727e-17),
    11: (-5.2348, -2.3533e-07, -2.0619e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (181.19, 6.5, 1.49018),  # 1
        (43.702, 63.36, None),
        (127.16, 6.7, 1.84666),
        (-3310.8, d4, None),
        (-58.885, 5.02, 1.80518),  # 5
        (133.19, 14.07, 1.743),
        (-70.768, 0.21, None),
        (388.0, 15.12, 1.49018),
        (-60.35, d9, None),
        (0.0, 2.0, 1.49018),  # 10
        (-76.601, 10.0, None),
        (0.0, 3.0, 1.51633),
        (0.0, d13, None),  # 13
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
print(json.dumps(out))
