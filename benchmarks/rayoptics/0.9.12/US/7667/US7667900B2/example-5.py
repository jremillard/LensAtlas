"""Zoom lens, 5 elements, 5.87 to 16.6 mm, f/2.92 to 4.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (13.72252, 8.37518, 0.370149),
    2: (6.6147, 10.63169, 0.370192),
    3: (0.51181, 16.11076, 0.37031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8234, 0.00042126, 1.2976e-06, 1.8897e-07, -2.8699e-09),
    6: (0.0, 0.0010178, 1.1119e-05, -9.6161e-06, 5.5973e-07),
    10: (11.2503, 0.0018022, 6.4467e-05, 3.2632e-05, 2.756e-08),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (37.0598, 1.0, 1.85135),  # 1
        (4.9359, 1.75, None),
        (7.8587, 1.6, 1.84666),
        (16.5416, d4, None),
        (4.6342, 1.9, 1.6935),  # 5
        (-6517.435, 0.55, None),
        (-70.0933, 1.1, 1.84666),
        (5.8445, 0.3182, None),
        (19.5418, 1.15, 1.7276),
        (-11.2979, d10, None),  # 10
        (0.0, 0.6, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.5168),
        (0.0, d14, None),  # 14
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
