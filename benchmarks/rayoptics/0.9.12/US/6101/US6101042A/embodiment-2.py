"""Zoom lens, 19 elements, 29 to 102 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d16, d25, d36
    1: (2.73032, 21.66578, 11.66079, 37.995587),
    2: (17.82507, 8.84055, 4.35968, 59.799031),
    3: (47.26391, 0.86957, 5.30237, 74.925715),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    6: (999.0, -4.7493e-06, 1.1274e-05, -9.0459e-08, -7.5539e-09, -1.5099e-11, 1.087e-11, 0.0, 1.4277e-14, 0.0, -1.6698e-17),
    18: (-3.0877, 0.0, -3.5033e-07, 0.0, -5.9962e-10, 0.0, 5.6262e-13, 0.0, -2.0998e-15, 0.0, 0.0),
    35: (3.2672, 0.0, -1.1752e-05, 0.0, -2.5755e-08, 0.0, 6.7913e-11, 0.0, -3.5993e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d16, d25, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (138.0338, 2.5, 1.860741),  # 1
        (86.2829, 8.0, 1.603001),
        (310.5821, 0.1, None),
        (62.6388, 9.0, 1.603001),
        (204.3354, d5, None),  # 5
        (-3985.3887, 1.7, 1.796681),
        (20.5519, 8.0, None),
        (-60.718, 5.0, 1.648311),
        (-21.3495, 1.6, 1.840421),
        (118.2802, 2.0, None),  # 10
        (128.4049, 5.5, 1.730378),
        (-36.6183, 2.7, None),
        (-21.7271, 1.8, 1.772789),
        (-56.8882, 0.1, None),
        (509.6681, 3.8, 1.60342),  # 15
        (-81.5241, d16, None),
        (0.0, 1.5, None),
        (75.1277, 9.0, 1.49782),
        (-51.5709, 0.1, None),
        (100.4141, 6.0, 1.49782),  # 20
        (-116.7426, 0.1, None),
        (89.3601, 4.5, 1.48749),
        (1946.9335, 4.0, None),
        (-52.3935, 1.8, 1.84666),
        (-295.4965, d25, None),  # 25
        (53.3123, 4.0, 1.5168),
        (149.8967, 2.0, None),
        (-408.5247, 1.8, 1.796681),
        (42.1073, 11.0, 1.6172),
        (-44.0017, 0.1, None),  # 30
        (93.5211, 5.5, 1.57501),
        (-73.0627, 3.76, None),
        (-39.4609, 1.8, 1.840421),
        (39.4398, 1.56, None),
        (37.6363, 7.0, 1.5168),  # 35
        (-78.0973, d36, None),  # 36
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
