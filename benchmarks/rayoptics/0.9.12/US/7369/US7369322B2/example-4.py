"""Camera lens, 12 elements, 5.944 to 17.832 mm, f/3.341 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d15, d20, d22, d26
    1: (5.722, 0.637, 6.115, 5.357, 1.969, 0.507933),
    2: (3.435, 2.924, 3.828, 2.939, 6.674, 0.514424),
    3: (0.5, 5.859, 0.893, 1.5, 11.048, 0.515357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000310989, -5.45204e-06, 3.83127e-08, -3.88721e-09),
    16: (0.0, -0.000194994, -4.16737e-06, 4.03009e-07, -1.22878e-08),
    21: (0.0, 0.000350328, 2.0476e-06, 3.61188e-07, 0.0),
    22: (0.0, 0.000613304, -1.91427e-06, 7.48724e-07, 0.0),
    23: (0.0, -0.000144805, 1.40616e-06, -6.15318e-09, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (351.165, 0.7, 1.7725),  # 1
        (6.797, 2.565, None),
        (0.0, 6.546, 1.84666),
        (0.0, d4, None),
        (40.391, 1.447, 1.497),  # 5
        (-15.211, 0.1, None),
        (12.74, 0.6, 1.84666),
        (7.254, 1.743, 1.883),
        (-294.605, d9, None),
        (-20.503, 0.6, 1.883),  # 10
        (13.04, 0.441, None),
        (-88.155, 1.315, 1.84666),
        (-5.268, 0.6, 1.883),
        (-3386.97, 0.3, None),
        (0.0, d15, None),  # 15
        (17.803, 2.21, 1.58913),
        (-9.353, 0.1, None),
        (20.547, 2.283, 1.497),
        (-8.786, 0.6, 1.84666),
        (-46.224, d20, None),  # 20
        (30.062, 0.85, 1.6028),
        (7.837, d22, None),
        (164.68, 2.198, 1.6028),
        (-11.057, 3.401, None),
        (0.0, 1.1, 1.5168),  # 25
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
