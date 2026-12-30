"""Zoom lens, 10 elements, 6.49 to 18.52 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20, d26
    1: (0.5, 10.2, 5.95, 3.75, 0.797833),
    2: (7.16, 3.54, 2.55, 7.15, 0.801747),
    3: (9.0, 1.7, 1.58, 8.12, 0.798571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -0.00014114, 1.0772e-06, -6.7295e-08, 0.0),
    19: (0.0, -0.00012281, -2.3454e-05, 8.7984e-07, -1.4301e-08),
    20: (0.0, 0.0013807, -3.2809e-05, 3.9492e-06, 0.0),
    21: (0.0, -0.0020327, -7.0278e-05, -5.4471e-06, 1.1988e-07),
    22: (0.0, -0.0015727, 6.9178e-06, -2.5869e-07, 5.4665e-09),
}  # fmt: skip


def rows(d7, d12, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (20.593, 0.6, 1.84666),  # 1
        (9.136, 2.32, None),
        (0.0, 4.84, 2.0033),
        (0.0, 4.84, 2.0033),
        (0.0, 0.2, None),  # 5
        (22.091, 1.93, 1.7725),
        (-20.302, d7, None),
        (-26.402, 0.5, 1.7725),
        (12.301, 0.64, None),
        (-27.111, 0.5, 1.6968),  # 10
        (7.638, 1.13, 1.84666),
        (37.195, d12, None),
        (0.0, 0.85, None),
        (9.709, 1.69, 1.58913),
        (-290.463, d15, None),  # 15
        (6.545, 2.22, 1.72916),
        (29.601, 1.04, 1.92286),
        (6.552, 0.81, None),
        (7.44, 2.57, 1.5247),
        (21.276, d20, None),  # 20
        (-9.324, 3.97, 1.5247),
        (-7.739, 0.65, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.2, None),
        (0.0, 0.5, 1.51633),  # 25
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
