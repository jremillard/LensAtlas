"""Zoom lens, 14 elements, 36.1 to 102.999 mm, f/3.66 to 4.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d16, d25
    1: (1.5, 16.3678, 9.2981, 40.127481),
    2: (9.3069, 8.3813, 3.7667, 50.784541),
    3: (17.4721, 1.2, 3.9133, 55.283244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.156e-06, 9.915e-09, -1.265e-10, 2.738e-13),
}  # fmt: skip


def rows(d5, d12, d16, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (144.1924, 1.0, 1.86074),  # 1
        (54.3963, 11.5202, 1.5168),
        (-165.3482, 0.1, None),
        (39.723, 6.4209, 1.7481),
        (169.1827, d5, None),  # 5
        (65.9992, 1.0, 1.67025),
        (14.4456, 6.1988, None),
        (-24.7662, 1.0, 1.7481),
        (26.6687, 3.0582, 1.86074),
        (190.9738, 0.1, None),  # 10
        (33.0077, 2.0674, 1.80458),
        (52.6947, d12, None),
        (0.0, 1.25, None),
        (68.5433, 4.8847, 1.51835),
        (-15.2964, 1.0, 1.80384),  # 15
        (-25.8558, d16, None),
        (22.3551, 6.4273, 1.50137),
        (-21.9904, 1.0, 1.79631),
        (64.7555, 4.9635, None),
        (-173.1803, 4.2913, 1.65844),  # 20
        (-23.3359, 5.7549, None),
        (69.017, 3.5924, 1.62041),
        (-57.0732, 2.2037, None),
        (-21.3551, 1.0, 1.79631),
        (-207.7394, d25, None),  # 25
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
