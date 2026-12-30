"""Zoom lens, 13 elements, 14.36 to 140.5 mm, f/3.85 to 4.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d24
    1: (1.2, 23.4, 2.969, 18.964, 34.027269),
    2: (21.358, 7.889, 11.179, 13.077, 47.773899),
    3: (34.134, 1.122, 37.599, 1.9, 48.070226),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.0531e-06, 3.6708e-09, 1.91e-10, 0.0),
    8: (0.0, -8.4129e-06, -3.0713e-08, -1.5671e-09, 1.3072e-11),
    15: (0.0, -2.609e-05, -2.5338e-08, 1.9102e-10, -1.7629e-12),
    23: (0.0, -6.2426e-06, -9.1416e-09, -1.1515e-10, -2.3728e-14),
    24: (0.0, 9.5538e-06, -6.6795e-09, -1.3701e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (91.994, 1.5, 1.84666),  # 1
        (46.027, 8.6, 1.60311),
        (-477.912, 0.1, None),
        (38.093, 5.0, 1.497),
        (147.554, d5, None),  # 5
        (90.488, 0.85, 1.7725),
        (14.432, 5.378, None),
        (-29.591, 0.85, 1.78386),
        (33.478, 0.1, None),
        (32.89, 4.7, 1.84666),  # 10
        (-22.731, 0.536, None),
        (-18.454, 0.75, 1.741),
        (164.135, d13, None),
        (0.0, 0.85, None),
        (21.823, 3.75, 1.48749),  # 15
        (-25.687, d16, None),
        (-34.785, 0.8, 1.84666),
        (-39.906, 0.8, 1.6968),
        (304.185, d19, None),
        (31.932, 5.823, 1.497),  # 20
        (-34.866, 0.7, 1.80518),
        (-358.865, 0.1, None),
        (72.193, 3.533, 1.60311),
        (-45.125, d24, None),  # 24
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
