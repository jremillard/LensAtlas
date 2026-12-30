"""Zoom lens for a 35 mm camera, 7 elements, 42 to 72 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14
    1: (28.3, 39.55),
    2: (12.7, 46.63),
    3: (1.0, 55.74),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    11: (11.3884, -1.08283e-05, -1.30588e-06, -1.85365e-07, -6.87096e-09, 2.30748e-09, 5.40297e-10, -3.41406e-11, 3.0109e-12, -1.12265e-12),
    12: (-97.6615, 5.08325e-06, 4.24355e-07, 1.43812e-07, 2.40718e-08, 2.64234e-09, 2.01226e-10, 1.51836e-11, -2.9129e-12, 3.07268e-13),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.6, 1.717),  # 1
        (25.633, 4.97, None),
        (30.137, 3.5, 1.71736),
        (62.261, d4, None),
        (27.946, 3.0, 1.60311),  # 5
        (-226.127, 0.2, None),
        (19.624, 3.0, 1.60311),
        (61.307, 3.0, None),
        (762.31, 5.5, 1.80518),
        (15.329, 4.46, None),  # 10
        (31.437, 2.5, 1.6727),
        (-68.352, 0.56, None),
        (-64.657, 1.0, 1.67003),
        (1038.338, d14, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
