"""Ultra-short-throw projection lens with three mirrors, f/2.42, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.21  # no value depends on it

POSITIONS = {  # object distance, d1, d2, d3, d5
    1: (580.0, -61.722, 61.722, -77.8314, -5.0184),
    2: (465.7, -61.9333, 61.9333, -77.8453, -5.0044),
    3: (768.7, -61.5121, 61.5121, -77.8172, -5.0325),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-0.5935412268, 5.793554312417e-06, -1.11905263501e-06, 9.131794404335e-08, -3.92841380974e-09, 4.862338573163e-11, 1.853489933057e-12, -6.320621987211e-14, 4.448647087563e-17, 2.039530617831e-17, -1.727603440924e-19, -2.687917378254e-21, 3.547539012094e-23, 1.190489190506e-25, -2.269917198121e-27),
    2: (3.5885933888, -1.387826329886e-05, 1.657330865179e-05, -7.644385502407e-07, 1.158898366067e-07, -1.167919711992e-08, 4.30130651286e-10, 3.140851347076e-11, -3.004305215522e-12, 1.605901356648e-14, 4.878636417291e-15, -9.512880942238e-17, -2.731408388446e-18, 6.446878783079e-20, 2.585560664132e-22),
    3: (-0.5935412268, 5.793554312417e-06, -1.11905263501e-06, 9.131794404335e-08, -3.92841380974e-09, 4.862338573163e-11, 1.853489933057e-12, -6.320621987211e-14, 4.448647087563e-17, 2.039530617831e-17, -1.727603440924e-19, -2.687917378254e-21, 3.547539012094e-23, 1.190489190506e-25, -2.269917198121e-27),
    4: (0.0, 0.0, 1.219596474307e-05, 0.0, 1.123666572218e-07, 0.0, -9.457086944538e-09, 0.0, 2.666421874018e-10, 0.0, -3.382454813996e-12, 0.0, 1.703476935049e-14, 0.0, 0.0),
    5: (0.0, 0.0, 3.705330434447e-05, 0.0, -1.599207418122e-07, 0.0, 2.706003588225e-09, 0.0, -1.052376551836e-11, 0.0, 1.84666788566e-13, 0.0, -3.576362417759e-16, 0.0, 0.0),
}  # fmt: skip


def rows(d1, d2, d3, d5):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-53.9872, d1, "mirror"),  # 1
        (-56.2357, d2, "mirror"),
        (-53.9872, d3, "mirror"),
        (-49.9185, -5.7598, 1.68948),
        (-15.5012, d5, None),  # 5
        (-27.0474, -3.849, 1.60562),
        (27.2274, -2.1206, None),
        (0.0, -15.2563, None),
        (-60.7265, -7.1712, 1.497),
        (13.2828, -5.265, 1.8),  # 10
        (34.4251, -6.9681, None),
        (-191.0862, -5.8448, 1.62041),
        (33.5192, -12.0, None),
        (0.0, -26.05, 1.5168),
        (0.0, -0.2018, None),  # 15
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
