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
    1: (1e10, 1.03304, 17.68828, 10.33446, 40.9636),
    2: (1e10, 19.9229, 6.97927, 3.38074, 60.1886),
    3: (1e10, 36.32344, 1.63342, 4.51906, 72.27731),
    4: (818.918, 1.03304, 18.44372, 9.57902, 40.9636),
    5: (1406.8122, 19.9229, 7.62691, 2.7331, 60.1886),
    6: (2172.3636, 36.32344, 2.33884, 3.81364, 72.27731),
    7: (322.4252, 1.03304, 19.45996, 8.56278, 40.9636),
    8: (301.9732, 19.9229, 9.44826, 0.91175, 60.1886),
    9: (277.6914, 36.32344, 5.43293, 0.71955, 72.27731),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (25.4596, 3.1153e-06, -8.2845e-09, 3.9959e-12, 2.9262e-15),
    13: (-1.7486, -3.5126e-06, 1.0893e-08, 9.4532e-12, 2.5003e-14),
}  # fmt: skip


def rows(d5, d15, d23, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (307.9976, 2.0, 1.90265),  # 1
        (85.4992, 12.0, 1.603001),
        (-276.5687, 0.1, None),
        (50.3496, 8.5, 1.603001),
        (107.0732, d5, None),  # 5
        (146.0277, 1.7, 1.840421),
        (18.0859, 6.0, None),
        (103.2378, 1.8, 1.79631),
        (46.1503, 4.695, None),
        (82.6765, 9.0, 1.7552),  # 10
        (-16.4335, 1.7, 1.772789),
        (-97.0615, 3.0603, None),
        (-27.6059, 1.7, 1.840421),
        (3087.586, 4.0, 1.5168),
        (-40.2249, d15, None),  # 15
        (0.0, 3.0, None),
        (-916.5617, 4.5, 1.5168),
        (-54.8179, 0.1, None),
        (116.74, 5.0, 1.5168),
        (-156.4603, 0.1, None),  # 20
        (96.8495, 8.5, 1.49782),
        (-45.1757, 2.0, 1.804581),
        (-167.2371, d23, None),
        (47.4731, 7.0, 1.61272),
        (1002.6385, 1.8, 1.713),  # 25
        (67.3927, 7.0, None),
        (0.0, 5.55, None),
        (90.2561, 2.0, 1.796681),
        (44.4569, 3.0, None),
        (322.3737, 7.0, 1.61272),  # 30
        (-68.744, 0.1, None),
        (49.0927, 10.0, 1.48749),
        (-54.02, 2.65, None),
        (-43.4308, 2.0, 1.840421),
        (-255.6196, d35, None),  # 35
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
