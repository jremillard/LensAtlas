"""Wide-angle lens, 17 elements, 13.324 to 13.38 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.67  # no value depends on it

POSITIONS = {  # object distance, d20, d29
    1: (1e10, 3.77748, 38.08638),
    2: (509.9354, 3.44122, 38.42264),
    3: (108.7109, 2.4348, 39.42906),
    4: (52.3863, 1.45963, 40.40423),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    4: (-0.9388, -9.7966e-05, -2.7851e-06, 0.0, 2.2262e-08, 0.0, -2.63446e-10, 0.0, 6.8488e-13, 0.0, 6.6684e-17, 0.0, -2.8207e-18, 0.0, 3.3266e-21),
    9: (-0.144, 7.7972e-05, 3.2924e-05, 0.0, -8.5818e-09, 0.0, -1.7984e-11, 0.0, -5.7832e-14, 0.0, -4.0429e-14, 0.0, 1.8565e-16, 0.0, -2.4524e-19),
}  # fmt: skip


def rows(d20, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (49.1686, 3.2, 1.7725),  # 1
        (29.0414, 10.45, None),
        (36.931, 3.15, 1.744429),
        (16.5607, 8.2, None),
        (49.1426, 5.45, 1.5168),  # 5
        (109.6301, 2.2, None),
        (-1351.7476, 2.45, 1.794997),
        (18.0, 0.1, 1.55223),
        (18.5889, 11.55, None),
        (84.9665, 1.8, 1.83481),  # 10
        (15.6386, 15.85, 1.64769),
        (-36.5124, 1.2, None),
        (77.0703, 6.0, 1.53172),
        (-180.4056, 1.55, None),
        (59.6966, 9.3, 1.53172),  # 15
        (-26.7247, 0.45, None),
        (126.8401, 3.85, 1.51742),
        (-17.4698, 1.3, 1.834),
        (48.0387, 2.0, None),
        (0.0, d20, None),  # 20
        (-772.3579, 4.0, 1.48749),
        (-13.7605, 1.3, 1.7725),
        (-17.5351, 0.1, None),
        (-341.9896, 1.3, 1.794997),
        (19.3148, 3.7, 1.49782),  # 25
        (-62.8479, 0.3, None),
        (69.1177, 4.0, 1.49782),
        (-17.6971, 1.0, 1.804),
        (-42.0166, d29, None),  # 29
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
out["bf_2"] = focus(lens)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
out["m_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
out["m_4"] = magnification(lens)
print(json.dumps(out))
