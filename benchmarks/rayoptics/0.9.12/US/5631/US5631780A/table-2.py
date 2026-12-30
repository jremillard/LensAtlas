"""Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (1e10, 3.9552, 38.0879),
    2: (716.8762, 3.1049, 38.9459),
    3: (174.8345, 0.7174, 41.4366),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.1127, -7.1339e-06, -6.908e-08, 2.747e-10, -1.3098e-12),
    15: (2.0841, 2.4916e-05, 4.1989e-08, -2.6002e-11, 2.9292e-14),
}  # fmt: skip


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (51.5712, 2.0, 1.77279),  # 1
        (25.1944, 9.0, None),
        (86.8911, 4.0, 1.80384),
        (489.8414, d4, None),
        (38.0686, 1.7, 1.6935),  # 5
        (18.3161, 5.9, None),
        (78.1429, 14.0, 1.5168),
        (65.7046, 0.1, None),
        (30.3334, 9.2, 1.84042),
        (-54.0038, 0.1, None),  # 10
        (-255.4688, 1.5, 1.4645),
        (38.7141, 11.25, None),
        (-17.1388, 1.5, 1.86074),
        (85.9389, 5.0, 1.79631),
        (-35.4691, 0.1, None),  # 15
        (-643.3219, 6.75, 1.7481),
        (-26.7136, 0.05, None),
        (-57.3961, 4.5, 1.713),
        (-29.1781, d19, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
