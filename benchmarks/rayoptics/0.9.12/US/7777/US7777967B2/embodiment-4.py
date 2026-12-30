"""Zoom lens, 10 elements, 5.95 to 28.09 mm, f/2.9 to 5.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d17, d19, d23
    1: (33.41, 1.0, 1.64, 3.09, 0.997797),
    2: (11.37, 2.26, 1.61, 11.78, 0.980703),
    3: (1.03, 5.97, 2.63, 28.21, 1.005123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.25588e-05, -3.09028e-07, 2.24626e-08, -1.69239e-10),
    4: (0.0, -0.000222719, -2.65814e-06, 6.13052e-08, -7.1159e-10),
    10: (0.0, -5.67844e-05, -1.14558e-06, 1.38465e-09, -1.05783e-10),
    13: (0.0, -5.63408e-05, 3.52892e-06, -1.01261e-07, 2.88418e-09),
    18: (0.0, -1.67335e-05, -3.17407e-07, 1.85817e-08, -2.09279e-10),
}  # fmt: skip


def rows(d6, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (16.332, 1.31, 1.7725),  # 1
        (8.311, 5.55, None),
        (975.319, 1.08, 1.7725),
        (10.293, 1.04, None),
        (22.119, 2.35, 1.84666),  # 5
        (399.235, d6, None),
        (13.558, 3.12, 1.72825),
        (10.304, 3.0, 1.48749),
        (-95.784, 1.9, None),
        (10.029, 2.69, 1.58913),  # 10
        (89.866, d11, None),
        (0.0, 1.5, None),
        (500.0, 0.8, 1.607),
        (8.505, 6.05, None),
        (11.333, 3.82, 1.5168),  # 15
        (-8.099, 0.8, 1.834),
        (258.976, d17, None),
        (37.005, 1.92, 1.84666),
        (-50.029, d19, None),
        (0.0, 0.93, 1.54892),  # 20
        (0.0, 0.8, None),
        (0.0, 0.5, 1.5),
        (0.0, d23, None),  # 23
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
