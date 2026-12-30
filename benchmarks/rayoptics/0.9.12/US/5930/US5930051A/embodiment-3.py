"""Zoom lens, 18 elements, 29 to 102 mm, f/2.9 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d13, d19, d31
    1: (1e10, 1.83627, 22.32971, 11.31896, 37.98123),
    2: (1e10, 22.72541, 10.19405, 3.03864, 61.16613),
    3: (1e10, 53.09288, 1.34451, 4.67401, 88.18752),
    4: (811.7788, 1.83627, 23.32611, 10.32256, 37.98702),
    5: (1405.1221, 22.72541, 10.86273, 2.36996, 61.1719),
    6: (2864.7992, 53.09288, 1.97746, 4.04106, 88.1933),
    7: (416.9342, 1.83627, 24.17644, 9.47223, 38.00074),
    8: (393.2761, 22.72541, 12.2651, 0.96759, 61.22108),
    9: (343.1016, 53.09288, 4.96317, 1.05535, 88.37564),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.053, -8.8259e-06, -2.9058e-08, 2.4806e-12, -5.6231e-13),
    11: (-0.8889, 3.9831e-06, 1.6644e-08, 2.6586e-11, 5.5128e-14),
}  # fmt: skip


def rows(d5, d13, d19, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (227.5952, 2.0, 1.804581),  # 1
        (128.3164, 7.5, 1.49782),
        (-327.5485, 0.1, None),
        (57.1487, 5.6, 1.49782),
        (97.6515, d5, None),  # 5
        (116.5721, 1.7, 1.772789),
        (15.3058, 9.5846, None),
        (66.3316, 7.0, 1.74),
        (-21.6039, 1.4, 1.772789),
        (-306.6468, 2.8, None),  # 10
        (-28.1291, 1.4, 1.772789),
        (2082.501, 3.0, 1.5168),
        (-44.8556, d13, None),
        (0.0, 2.5, None),
        (260.8368, 5.5, 1.51823),  # 15
        (-49.6218, 0.1, None),
        (62.8903, 10.0, 1.58913),
        (-32.357, 2.0, 1.79504),
        (-117.0664, d19, None),
        (57.3096, 3.8, 1.51823),  # 20
        (118.3217, 2.0, None),
        (92.3253, 5.0, 1.5168),
        (-98.6964, 1.6, 1.796681),
        (92.8815, 9.0151, None),
        (260.8967, 1.7, 1.840421),  # 25
        (42.1391, 10.0, 1.51451),
        (-36.849, 0.1, None),
        (81.0309, 5.0, 1.5168),
        (-149.2401, 4.0, None),
        (-34.9712, 2.0, 1.772789),  # 30
        (-84.5986, d31, None),  # 31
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
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_9"] = focus(lens)
print(json.dumps(out))
