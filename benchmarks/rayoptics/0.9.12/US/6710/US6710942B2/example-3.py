"""Super wide-angle lens, 20.6 mm, f/1.44, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d22, d24
    1: (1e10, 4.06995, 0.81269, 37.25891),
    2: (824.8475, 2.0935, 2.1962, 37.85185),
    3: (817.8938, 2.80176, 1.5102, 37.8296),
    4: (816.5739, 2.93687, 1.37923, 37.82545),
    5: (350.1085, 1.07458, 2.46014, 38.60683),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-0.5685, -3.0106e-05, -4.6479e-06, 0.0, 6.8034e-09, 0.0, -5.5751e-11, 0.0, 7.7818e-14, 0.0, -2.5455e-17, 0.0, -5.8611e-20),
    8: (0.0819, 5.0177e-05, -5.3181e-08, 2.1734e-07, 5.9036e-09, 4.695e-10, -5.2206e-11, 0.0, 9.1362e-14, 0.0, -2.1538e-17, 0.0, 0.0),
    20: (4.9407, 0.0, 1.9329e-05, 0.0, 4.2357e-08, 0.0, -1.2501e-11, 0.0, -3.0992e-14, 0.0, 9.6159e-17, 0.0, 1.2212e-18),
}  # fmt: skip


def rows(d5, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (74.837, 2.0, 1.804),  # 1
        (24.7, 0.2, 1.55307),
        (18.6516, 17.3, None),
        (38.6123, 4.0, 1.84666),
        (80.5429, d5, None),  # 5
        (123.5009, 1.7, 1.7725),
        (29.0, 0.1, 1.55307),
        (28.7241, 4.65, None),
        (0.0, 2.0, None),
        (52.7728, 6.0, 1.603001),  # 10
        (-35.9197, 1.0, 1.651599),
        (278.4907, 0.1, None),
        (38.5522, 7.45, 1.834),
        (-163.8707, 0.1, None),
        (81.9485, 3.0, 1.48749),  # 15
        (42.7705, 3.85, None),
        (0.0, 7.0, None),
        (-34.7197, 1.5, 1.84666),
        (33.2411, 7.0, 1.748099),
        (-45.7479, 0.1, None),  # 20
        (263.2851, 3.0, 1.748099),
        (-180.0589, d22, None),
        (-160.9083, 5.7, 1.748099),
        (-28.262, d24, None),  # 24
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
out["m_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_5"] = magnification(lens)
out["image_5"] = focus(lens)
print(json.dumps(out))
