"""Zoom lens, 13 elements, 1 to 33.014 mm, f/3.44 to 7.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d23, d27
    1: (0.16591, 6.31044, 0.35369, 2.40383, 0.201492),
    2: (5.18302, 1.76185, 3.42225, 1.80081, 0.201543),
    3: (9.42391, 0.40293, 3.43503, 3.34136, 0.201522),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00789275, -0.00301708, 0.000636519, -6.97691e-05),
    7: (0.0, 0.00330991, 0.0, 0.0, 0.0),
    15: (-0.3439, -0.00738987, -0.000150897, 0.0, 0.0),
    16: (0.0, 0.0153603, -0.00227791, 0.000459659, 0.0),
    23: (0.0, -0.00272857, 0.0125833, -0.009303, 0.0),
    24: (-0.6749, -0.00357076, 0.0195051, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (17.27752, 0.22516, 1.85026),  # 1
        (8.24227, 0.85326, 1.497),
        (-68.02316, 0.0237, None),
        (8.4169, 0.62809, 1.603),
        (69.25706, d5, None),  # 5
        (114.76917, 0.11851, 1.79063),
        (1.54607, 0.93384, None),
        (-3.62291, 0.11851, 1.83481),
        (43.32976, 0.0237, None),
        (3.86387, 0.51581, 1.92286),  # 10
        (-6.04005, 0.09955, None),
        (-3.37816, 0.11851, 1.7859),
        (22.40315, d13, None),
        (0.0, 0.16591, None),
        (1.61841, 0.60377, 1.618806),  # 15
        (-6.20745, 0.0237, None),
        (2.99653, 0.45033, 1.497),
        (-5.12171, 0.09481, 1.881003),
        (1.40762, 0.07848, None),
        (2.14473, 0.46265, 1.497),  # 20
        (-4.2726, d21, None),
        (4.35903, 0.16591, 1.497103),
        (1.73554, d23, None),
        (2.84164, 0.47926, 1.5311),
        (-29.19401, 0.14221, None),  # 25
        (0.0, 0.16828, 1.5168),
        (0.0, d27, None),  # 27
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
