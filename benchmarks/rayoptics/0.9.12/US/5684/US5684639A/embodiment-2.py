"""Zoom lens, 12 elements, 39.0812 to 154.3565 mm, f/3.9 to 10.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d9, d11, d17, d23
    1: (1e10, 2.1497, 4.4376, 4.159, 17.9465, 9.1422),
    2: (1e10, 12.6428, 2.4494, 6.1472, 10.0271, 30.9642),
    3: (1e10, 25.1795, 1.264, 7.3326, 2.9123, 70.6673),
    4: (1123.79, 2.1497, 5.4871, 3.1095, 17.9465, 9.1422),
    5: (2189.52, 12.6428, 3.2375, 5.3591, 10.0271, 30.9642),
    6: (4493.82, 25.1795, 1.9547, 6.6419, 2.9123, 70.6673),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.0941e-05, -3.9812e-08, -1.5955e-09, 9.5746e-12),
}  # fmt: skip


def rows(d3, d9, d11, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (73.9153, 4.048, 1.48749),  # 1
        (-41.679, 1.392, 1.86074),
        (-63.976, d3, None),
        (-45.4062, 1.139, 1.79668),
        (22.0493, 0.886, None),  # 5
        (18.6251, 3.163, 1.78472),
        (-1821.6338, 1.012, None),
        (-19.25, 1.139, 1.79668),
        (-76.9025, d9, None),
        (286.901, 2.151, 1.5168),  # 10
        (-20.7474, d11, None),
        (0.0, 2.277, None),
        (-44.8063, 1.265, 1.58518),
        (-63.1809, 0.38, None),
        (25.2665, 5.06, 1.48749),  # 15
        (-15.9045, 1.265, 1.86074),
        (-24.9542, d17, None),
        (-62.6021, 3.163, 1.80458),
        (-23.2612, 0.253, None),
        (-76.7389, 1.265, 1.79668),  # 20
        (-3485.2922, 4.301, None),
        (-15.1395, 1.518, 1.77279),
        (-626.9579, d23, None),  # 23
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
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
