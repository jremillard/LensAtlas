"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d13
    1: (12.7002, 3.0, 3.0968),
    2: (7.1366, 4.0616, 7.5989),
    3: (2.0, 7.6089, 9.1882),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0004139, -1.7765e-06, 2.2553e-08),
    7: (0.0, -0.00021132, -4.9603e-06, -5.6814e-08),
    11: (0.0, 0.00076745, 3.0761e-06, 9.3343e-07),
    15: (0.0, 0.0010585, -1.481e-05, 1.4562e-07),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-15.01, 8.3, 1.5091),  # 1
        (0.0, 0.9, None),
        (-6.59, 1.1, 1.744),
        (6.89, 2.89, 1.6989),
        (-16.61, d5, None),  # 5
        (0.0, 0.0, None),
        (6.8, 4.36, 1.4875),
        (-14.79, 0.1, None),
        (8.99, 1.96, 1.4875),
        (-13.39, 1.1, 1.7552),  # 10
        (24.94, d11, None),
        (-30.73, 1.3, 1.5174),
        (5.55, d13, None),
        (20.18, 2.3, 1.575),
        (-7.62, 0.11, None),  # 15
        (0.0, 1.2, 1.5163),
        (0.0, 1.34, 1.5477),
        (0.0, 0.3, None),
        (0.0, 0.75, 1.5163),
        (0.0, 1.19, None),  # 20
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
