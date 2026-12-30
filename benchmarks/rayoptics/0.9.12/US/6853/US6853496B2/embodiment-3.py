"""Zoom lens, 9 elements, 7.8 to 40.39 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16, d20
    1: (0.73, 21.96, 8.51, 2.34, 0.800471),
    2: (6.14, 16.55, 11.58, 1.72, 0.80296),
    3: (11.25, 11.44, 14.81, 1.5, 0.798703),
    4: (19.78, 2.91, 20.62, 2.91, 0.789022),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -6.6384e-05, -6.6782e-07, 1.4929e-09),
    10: (0.0, 7.3414e-06, 2.8932e-06, 2.692e-07),
    11: (0.0, 0.00022084, 3.7592e-06, 3.4787e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (36.033, 1.0, 1.84666),  # 1
        (23.377, 3.0, 1.755),
        (1255.273, d3, None),
        (28.83, 0.8, 1.883),
        (8.179, 3.1, None),  # 5
        (-24.064, 0.8, 1.7725),
        (24.387, 0.4, None),
        (13.009, 2.3, 1.84666),
        (84.939, d9, None),
        (10.785, 2.79, 1.58913),  # 10
        (-28.209, 0.1, None),
        (5.621, 2.4, 1.497),
        (9.05, 0.8, 1.84666),
        (4.504, d14, None),
        (14.262, 2.0, 1.6968),  # 15
        (51.252, d16, None),
        (0.0, 1.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, d20, None),  # 20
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
