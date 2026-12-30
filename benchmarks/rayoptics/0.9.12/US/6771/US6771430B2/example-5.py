"""Zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.9 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d7, d16, d22
    1: (16.4238, 11.0, 8.531, 1.029913),
    2: (1.2, 11.0, 16.2158, 1.015575),
    3: (1.2, 3.6711, 26.8626, 0.987812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9, 0.00011806, 7.9398e-07, -2.2635e-09, 7.9549e-11),
    9: (0.0, -6.6595e-05, -3.2353e-07, 3.3464e-09, -1.0176e-10),
    17: (0.0, -1.1657e-05, 1.1014e-06, -2.629e-08, 2.7356e-10),
}  # fmt: skip


def rows(d6, d7, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (26.3278, 1.7, 1.74001),  # 1
        (8.1533, 5.75, None),
        (-174.3801, 0.9, 1.48749),
        (23.4928, 2.4, None),
        (17.9444, 3.2, 1.84666),  # 5
        (33.9654, d6, None),
        (0.0, d7, None),
        (0.0, 0.5, None),
        (10.3019, 2.55, 1.66547),
        (-69.616, 0.1, None),  # 10
        (14.8088, 2.55, 1.60562),
        (-14.8001, 2.0, 1.801),
        (7.8543, 0.9, None),
        (27.6364, 0.9, 1.801),
        (8.6622, 2.7, 1.61272),  # 15
        (-25.3313, d16, None),
        (29.5916, 2.3, 1.66547),
        (-258.5473, 1.922, None),
        (0.0, 2.76, 1.4585),
        (0.0, 1.441, None),  # 20
        (0.0, 0.5, 1.5168),
        (0.0, d22, None),  # 22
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
