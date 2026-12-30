"""Zoom lens, 6 elements, 28.83 to 102.38 mm, f/3.71 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (1.49, 8.73, 3.06, 2.85, 17.12, 6.348583),
    2: (1.64, 14.26, 7.24, 5.91, 5.44, 36.952461),
    3: (3.36, 0.86, 8.88, 10.58, 4.31, 65.426093),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-22.82, -0.0001474, 1.145e-08, -5.666e-09),
    11: (-0.02726, 6.307e-06, 3.236e-08, -5.515e-11),
    12: (-0.1579, 1.052e-05, 3.604e-08, -9.831e-11),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (519.61, 1.6, 1.80518),  # 1
        (-351.51, d2, None),
        (-112.82, 1.3, 1.49699),
        (28.78, d4, None),
        (13.78, 2.5, 1.49699),  # 5
        (2684.81, d6, None),
        (0.0, 1.0, None),
        (-35.81, 2.8, 1.84665),
        (1454.82, d9, None),
        (-317.5, 4.5, 1.77249),  # 10
        (-16.39, d11, None),
        (-15.81, 1.8, 1.63999),
        (-425.93, d13, None),  # 13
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
