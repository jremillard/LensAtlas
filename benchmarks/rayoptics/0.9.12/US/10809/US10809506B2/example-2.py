"""Ultra-short-throw projection lens with three mirrors, f/2.4, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.21  # no value depends on it

POSITIONS = {  # object distance, d1, d2, d3, d9
    1: (580.0, -64.3685, 64.3685, -82.4967, -4.269),
    2: (465.7, -64.6623, 64.6623, -82.409, -4.3568),
    3: (768.7, -64.0776, 64.0776, -82.5849, -4.1808),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-0.6220312544, 2.667241776747e-06, -7.770521214669e-07, 7.124291038889e-08, -3.429422457431e-09, 5.631547824549e-11, 1.181267721498e-12, -5.454391476735e-14, 2.407555008628e-16, 1.467562525986e-17, -1.692365486226e-19, -1.518392901347e-21, 2.704228514735e-23, 4.13128495571e-26, -1.392059836099e-27),
    2: (3.2022808042, -2.968641047861e-05, 1.773442406997e-05, -9.169489138115e-07, 1.510055323918e-07, -1.590177957984e-08, 4.514706827564e-10, 5.15514761499e-11, -3.519594675817e-12, -2.494268998731e-14, 6.174030209701e-15, -5.249593013026e-17, -4.147393823072e-18, 4.602491487081e-20, 8.637143700878e-22),
    3: (-0.6220312544, 2.667241776747e-06, -7.770521214669e-07, 7.124291038889e-08, -3.429422457431e-09, 5.631547824549e-11, 1.181267721498e-12, -5.454391476735e-14, 2.407555008628e-16, 1.467562525986e-17, -1.692365486226e-19, -1.518392901347e-21, 2.704228514735e-23, 4.13128495571e-26, -1.392059836099e-27),
}  # fmt: skip


def rows(d1, d2, d3, d9):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-56.0609, d1, "mirror"),  # 1
        (-54.4207, d2, "mirror"),
        (-56.0609, d3, "mirror"),
        (138.3314, -1.5007, 1.80518),
        (-37.704, -2.2927, None),  # 5
        (26.3535, -2.4872, 1.48749),
        (18.6161, -5.3868, None),
        (-36.7009, -3.9411, 1.62588),
        (43.2626, d9, None),
        (0.0, -17.68, None),  # 10
        (-65.1918, -6.0112, 1.497),
        (16.1174, -1.5809, 1.80518),
        (50.9478, -12.4039, None),
        (-310.6279, -4.9931, 1.804),
        (40.2969, -12.0, None),  # 15
        (0.0, -26.05, 1.5168),
        (0.0, -0.1842, None),  # 17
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
