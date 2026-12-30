"""Zoom lens, 8 elements, 5.8 to 22.2 mm, f/2.91 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (16.74, 4.75, 1.0),
    2: (6.52, 4.98, 4.78),
    3: (1.5, 5.32, 11.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000602756, 3.47805e-05, -9.06023e-07, 8.5302e-09),
    2: (0.0, -0.00105771, 2.49321e-05, -5.65594e-07, -1.63882e-08),
    6: (-0.246, -0.000127449, -7.86582e-06, 1.174e-06, 0.0),
    9: (5390.316, 0.00101581, 3.65454e-05, 1.66136e-06, 7.3286e-07),
    12: (0.385, -0.00103478, -3.03171e-06, -1.20709e-05, 9.6585e-07),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-111.266, 0.7, 1.883),  # 1
        (5.909, 1.26, None),
        (10.112, 1.96, 1.84666),
        (50.504, d4, None),
        (0.0, 0.0, None),  # 5
        (4.481, 2.4, 1.51633),
        (11.342, 0.5, 1.90366),
        (4.207, 2.15, 1.62263),
        (-252.084, 0.14, None),
        (9.356, 1.25, 1.497),  # 10
        (18.335, d11, None),
        (-5.905, 0.7, 1.497),
        (30.761, 0.37, None),
        (9.095, 1.0, 1.51823),
        (98.713, d15, None),  # 15
        (0.0, 0.5, 1.53996),
        (0.0, 0.5, None),
        (0.0, 0.49, 1.51633),
        (0.0, 0.58, None),  # 19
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
