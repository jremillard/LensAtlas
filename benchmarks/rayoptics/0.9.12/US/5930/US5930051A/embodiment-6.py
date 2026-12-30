"""Zoom lens, 17 elements, 29 to 77.6 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d13, d19, d30
    1: (1e10, 1.21871, 19.06664, 13.40077, 38.6443),
    2: (1e10, 21.36961, 6.7302, 3.52987, 61.26511),
    3: (1e10, 42.8006, 1.31137, 5.45856, 75.70795),
    4: (819.5456, 1.21871, 19.91209, 12.55532, 38.6443),
    5: (1413.457, 21.36961, 7.35645, 2.90362, 61.26511),
    6: (2179.911, 42.8006, 1.95021, 4.81972, 75.70795),
    7: (309.2491, 1.21871, 21.13044, 11.33697, 38.6443),
    8: (288.6848, 21.36961, 9.24417, 1.0159, 61.26511),
    9: (256.301, 42.8006, 4.99474, 1.77519, 75.70795),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.248, -3.5332e-06, -1.1175e-08, 5.114e-12, -1.0452e-13),
    11: (0.528, 7.852e-06, 7.4448e-09, 7.8505e-12, -2.5023e-14),
}  # fmt: skip


def rows(d5, d13, d19, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-4424.2361, 2.0, 1.860741),  # 1
        (263.3742, 6.5, 1.49782),
        (-276.9713, 0.1, None),
        (63.8212, 7.5, 1.651599),
        (153.6678, d5, None),  # 5
        (106.213, 1.7, 1.772789),
        (16.7681, 14.2656, None),
        (48.6782, 9.0, 1.69911),
        (-22.4975, 1.7, 1.772789),
        (-155.8207, 2.8, None),  # 10
        (-38.5912, 1.7, 1.796681),
        (54.6263, 5.5, 1.51823),
        (-140.4089, d13, None),
        (0.0, 2.5, None),
        (271.7899, 7.0, 1.51823),  # 15
        (-47.51, 0.1, None),
        (69.4841, 11.0, 1.51823),
        (-35.5935, 2.0, 1.860741),
        (-93.3151, d19, None),
        (47.6503, 5.3, 1.51823),  # 20
        (94.9464, 11.7812, None),
        (136.0334, 3.5, 1.5168),
        (-211.0196, 1.6, 1.796681),
        (69.1637, 3.6737, None),
        (1875.5725, 6.0, 1.651599),  # 25
        (-43.3126, 0.2, None),
        (73.3868, 5.0, 1.5168),
        (-231.8568, 4.0, None),
        (-36.2115, 2.0, 1.840421),
        (-90.3805, d30, None),  # 30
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
