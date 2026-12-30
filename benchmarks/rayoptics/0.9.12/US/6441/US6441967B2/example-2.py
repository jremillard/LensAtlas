"""Zoom lens, 12 elements, 17.229 to 34.00123 mm, f/3.59 to 4.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d12, d21
    1: (1e10, 28.42071, 5.16566, 38.29481),
    2: (1e10, 12.78191, 5.16566, 46.49762),
    3: (1e10, 0.99974, 5.16566, 57.85554),
    4: (187.8488, 32.42986, 1.15651, 38.29481),
    5: (195.2848, 16.6059, 1.34167, 46.49762),
    6: (195.7094, 4.95936, 1.20604, 57.85554),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.435, 7.1876e-06, -3.6412e-09, 3.9918e-11, -3.3225e-14),
}  # fmt: skip


def rows(d9, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (50.7591, 2.5, 1.794997),  # 1
        (19.409, 7.0, None),
        (44.2666, 0.1, 1.50625),
        (28.8114, 2.0, 1.794997),
        (22.1978, 8.2, None),  # 5
        (-121.5705, 1.7, 1.744),
        (49.845, 6.8, None),
        (58.0463, 4.5, 1.79504),
        (-149.1721, d9, None),
        (51.029, 1.0, 1.788),  # 10
        (23.0254, 3.8, 1.50137),
        (-54.9749, d12, None),
        (0.0, 1.5, None),
        (17.6537, 14.2, 1.53996),
        (-27.2848, 1.3, 1.794997),  # 15
        (32.2874, 0.7, None),
        (110.4491, 1.3, 1.834),
        (14.0339, 5.3, 1.49782),
        (-23.3591, 0.1, None),
        (138.2833, 1.6, 1.53996),  # 20
        (-138.2833, d21, None),  # 21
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
print(json.dumps(out))
