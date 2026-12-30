"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.37  # no value depends on it

POSITIONS = {  # d31, d33, d41, d47
    1: (35.45, 7.66, 21.27, 0.198),
    2: (28.79, 9.85, 25.73, 0.198),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.88691446, -0.00065894103, 0.00031034568, -1.9110306e-05, 2.0244148e-08, 4.9481902e-08, -1.7498557e-09, -3.89194e-11, 3.5467125e-12, -2.5590642e-14, -3.0689086e-15, 6.5810233e-17, 1.1710144e-18, -4.686957e-20, -4.6096753e-23, 1.5156573e-23, -9.443086e-26, -1.9058195e-27, 1.9666672e-29),
    2: (0.3937797, -0.00042818965, 0.00021842204, -8.025752e-06, -5.7183488e-07, 5.013139e-08, -3.4559098e-10, -8.5455255e-11, 2.4193437e-12, 6.4276902e-14, -3.631693e-15, -3.3108809e-19, 2.4430492e-18, -2.7216684e-20, -7.5243744e-22, 1.5645048e-23, 4.1267533e-26, -2.7688587e-27, 1.646501e-29),
}  # fmt: skip


def rows(d31, d33, d41, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (-22.6306, 5.9995, 1.53158),  # 1
        (-46.7138, 8.3043, None),
        (77.1557, 1.7008, 1.71299),
        (16.8898, 10.3393, None),
        (-82.9618, 8.5322, 1.62299),  # 5
        (93.5141, 0.2001, None),
        (31.1489, 15.0001, 1.65412),
        (-31.4714, 0.9177, None),
        (-18.1243, 6.6216, 1.84666),
        (150.093, 1.3671, None),  # 10
        (-57.3936, 5.3613, 1.58913),
        (-20.3653, 0.1994, None),
        (58.8919, 8.1242, 1.497),
        (-29.206, 0.7957, None),
        (72.9576, 10.8371, 1.43875),  # 15
        (-25.3052, 1.3501, 1.84666),
        (-63.2838, 17.8309, None),
        (60.1968, 7.5705, 1.84666),
        (-187.5696, 0.2, None),
        (23.1521, 7.5293, 1.834),  # 20
        (38.5342, 4.7964, None),
        (-525.6254, 1.6994, 1.84666),
        (33.0512, 15.2132, None),
        (-20.6732, 4.7443, 1.58913),
        (-1085.7781, 4.2028, None),  # 25
        (-47.194, 14.9991, 1.84666),
        (-31.8171, 0.1996, None),
        (63.0329, 10.272, 1.83481),
        (-204.2807, 10.8859, None),
        (40.2281, 4.9994, 1.84666),  # 30
        (28.5239, d31, None),
        (43.2056, 4.0135, 1.8),
        (-13328.412, d33, None),
        (28.0868, 1.501, 1.84666),
        (19.6792, 8.9543, None),  # 35
        (-20.8211, 2.4642, 1.84666),
        (88.5678, 0.1683, None),
        (107.2229, 5.998, 1.497),
        (-25.379, 0.2001, None),
        (85.4617, 7.7044, 1.497),  # 40
        (-30.8769, d41, None),
        (-368.9721, 2.0214, 1.89286),
        (-281.4992, 0.2, None),
        (94.4011, 4.6018, 1.89286),
        (-161.4345, 16.995, None),  # 45
        (0.0, 39.605, 1.5168),
        (0.0, d47, None),  # 47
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
