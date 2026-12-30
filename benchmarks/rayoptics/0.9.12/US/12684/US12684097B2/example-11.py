"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.37  # no value depends on it

POSITIONS = {  # d31, d33, d41, d45
    1: (36.28, 7.18, 22.29, 0.2043),
    2: (29.68, 9.33, 26.75, 0.2043),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.902261565, -0.00069289621, 0.00031438137, -1.9236046e-05, 8.7611141e-09, 5.0395159e-08, -1.7544372e-09, -4.0610986e-11, 3.6005752e-12, -2.4666214e-14, -3.1458542e-15, 6.6412821e-17, 1.2161924e-18, -4.7849482e-20, -5.482774e-23, 1.5596577e-23, -9.6121827e-26, -1.9744372e-27, 2.0322306e-29),
    2: (0.4139603, -0.00047043161, 0.00022382019, -8.1620931e-06, -5.8995902e-07, 5.1153437e-08, -3.2721031e-10, -8.7788497e-11, 2.435325e-12, 6.6672038e-14, -3.6784656e-15, -1.3747543e-18, 2.4793391e-18, -2.7247247e-20, -7.6270198e-22, 1.5811217e-23, 4.1038804e-26, -2.8071111e-27, 1.6901228e-29),
}  # fmt: skip


def rows(d31, d33, d41, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-22.7258, 6.0009, 1.53158),  # 1
        (-47.1762, 8.3, None),
        (75.79, 1.6991, 1.71299),
        (16.7656, 10.2649, None),
        (-82.3123, 8.1701, 1.62299),  # 5
        (85.2835, 0.1991, None),
        (30.2415, 15.0003, 1.65412),
        (-31.2079, 0.8874, None),
        (-18.1442, 6.983, 1.84666),
        (156.6196, 1.3572, None),  # 10
        (-57.8974, 5.3816, 1.58913),
        (-20.3446, 0.1991, None),
        (57.461, 8.1936, 1.497),
        (-30.0735, 0.805, None),
        (74.9371, 10.872, 1.43875),  # 15
        (-25.4956, 1.3504, 1.84666),
        (-63.6004, 18.1142, None),
        (61.0765, 7.4925, 1.84666),
        (-198.9142, 0.201, None),
        (23.5949, 7.6071, 1.834),  # 20
        (40.4314, 4.8309, None),
        (-368.0565, 1.7004, 1.84666),
        (34.6824, 15.2071, None),
        (-21.4404, 5.6183, 1.58913),
        (10809.9889, 4.1602, None),  # 25
        (-52.0731, 14.9999, 1.84666),
        (-32.6922, 0.2009, None),
        (59.2368, 10.2562, 1.83481),
        (-268.3886, 9.505, None),
        (40.1723, 4.9997, 1.84666),  # 30
        (27.9147, d31, None),
        (42.928, 4.0034, 1.8),
        (-7562.5394, d33, None),
        (28.2414, 1.8504, 1.84666),
        (19.5348, 8.6297, None),  # 35
        (-20.902, 3.4533, 1.84666),
        (90.082, 0.1475, None),
        (105.6812, 6.0633, 1.497),
        (-25.6134, 0.2, None),
        (84.9085, 7.6112, 1.497),  # 40
        (-31.8299, d41, None),
        (86.1896, 4.7291, 1.89286),
        (-170.7689, 16.995, None),
        (0.0, 39.605, 1.5168),
        (0.0, d45, None),  # 45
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
