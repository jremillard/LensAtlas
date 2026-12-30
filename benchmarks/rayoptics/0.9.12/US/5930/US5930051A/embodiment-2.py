"""Zoom lens, 19 elements, 29 to 77.6 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d15, d23, d35
    1: (1e10, 0.8261, 19.46506, 12.07313, 38.3352),
    2: (1e10, 22.24225, 7.31749, 4.19484, 60.11634),
    3: (1e10, 42.0706, 1.45049, 5.05013, 76.15138),
    4: (819.3889, 0.8261, 20.31051, 11.22768, 38.3352),
    5: (1410.1899, 22.24225, 7.96035, 3.55198, 60.11634),
    6: (2181.1889, 42.0706, 2.08379, 4.41683, 76.15138),
    7: (307.5005, 0.8261, 21.53818, 10.00001, 38.3352),
    8: (284.3292, 22.24225, 9.90646, 1.60587, 60.11634),
    9: (253.4774, 42.0706, 5.13798, 1.36264, 76.16138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (24.1393, 3.4165e-06, -6.6394e-09, 2.8336e-12, -2.1355e-16),
    13: (-1.7942, -3.334e-06, 9.4927e-09, -4.6413e-12, 2.4339e-14),
}  # fmt: skip


def rows(d5, d15, d23, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (271.4309, 2.0, 1.834),  # 1
        (108.7819, 10.0, 1.49782),
        (-260.4901, 0.1, None),
        (53.5997, 7.0, 1.49782),
        (99.9946, d5, None),  # 5
        (146.2345, 1.7, 1.840421),
        (19.1783, 6.0, None),
        (97.7506, 1.8, 1.79631),
        (43.7419, 4.5, None),
        (66.9585, 9.0, 1.7552),  # 10
        (-19.5475, 1.7, 1.772789),
        (-76.6193, 2.5, None),
        (-29.2863, 1.7, 1.840421),
        (-201.8791, 2.5, 1.5168),
        (-64.3344, d15, None),  # 15
        (0.0, 3.0, None),
        (-207.9098, 4.5, 1.5168),
        (-53.0815, 0.1, None),
        (143.8793, 5.0, 1.5168),
        (-102.5909, 0.1, None),  # 20
        (82.8636, 8.5, 1.49782),
        (-45.7961, 2.0, 1.804581),
        (-181.8396, d23, None),
        (48.1959, 7.0, 1.61272),
        (-410.9511, 1.8, 1.713),  # 25
        (66.2294, 7.0, None),
        (0.0, 5.55, None),
        (82.8754, 2.0, 1.796681),
        (46.0863, 3.0, None),
        (243.6005, 7.0, 1.61272),  # 30
        (-60.642, 0.1, None),
        (56.8389, 10.0, 1.48749),
        (-59.1395, 2.65, None),
        (-43.8742, 2.0, 1.840421),
        (-324.6336, d35, None),  # 35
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
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_5"] = magnification(lens)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_6"] = magnification(lens)
out["bf_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_7"] = magnification(lens)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_8"] = magnification(lens)
out["bf_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_9"] = magnification(lens)
out["bf_9"] = focus(lens)
print(json.dumps(out))
