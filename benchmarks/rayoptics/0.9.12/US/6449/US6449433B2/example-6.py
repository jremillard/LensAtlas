"""Zoom lens, 15 elements, 7.1 to 68.6 mm, f/2.55 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24, d28, d30
    1: (0.9, 40.111, 0.537, 0.263, 4.148, 2.497996),
    2: (54.218, 0.619, 1.27, 19.944, 5.575, 2.492429),
    3: (57.909, 0.1, 1.348, 27.79, 2.763, 2.476059),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.9074e-05, -8.994e-08, 1.6625e-10, 0.0),
    7: (0.0, 4.4003e-06, 9.9743e-09, 0.0, 0.0),
    15: (0.0, -0.00011178, 1.0605e-06, -2.1375e-08, 2.224e-10),
    18: (0.0, -0.00024094, 1.1663e-06, -5.7504e-08, 6.6415e-10),
    23: (0.0, 0.00012224, -6.6295e-06, 7.4249e-08, 0.0),
    24: (0.0, 0.00029363, -5.703e-06, 8.0185e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d24, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (81.309, 1.4, 1.84666),  # 1
        (63.92, 4.957, 1.4931),
        (-2566.999, 0.1, None),
        (72.424, 2.914, 1.4931),
        (204.372, d5, None),  # 5
        (-2187.849, 1.2, 1.7725),
        (14.815, 8.614, None),
        (-22.207, 1.5, 1.84668),
        (-39.485, 0.1, None),
        (528.712, 4.283, 1.84666),  # 10
        (-27.851, 1.412, None),
        (-19.591, 1.0, 1.4931),
        (-80.805, d13, None),
        (0.0, 1.2, None),
        (20.034, 3.327, 1.77112),  # 15
        (2658.231, 0.1, None),
        (24.453, 1.028, 1.61287),
        (9.473, 0.432, None),
        (12.678, 2.612, 1.7545),
        (-167.012, d20, None),  # 20
        (-32.395, 6.981, 1.64379),
        (-11.929, 0.1, None),
        (-13.515, 1.708, 1.63456),
        (24.372, d24, None),
        (19.74, 4.77, 1.7985),  # 25
        (13.053, 0.1, None),
        (13.309, 5.694, 1.68636),
        (-129.207, d28, None),
        (0.0, 3.0, 1.5168),
        (0.0, d30, None),  # 30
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
