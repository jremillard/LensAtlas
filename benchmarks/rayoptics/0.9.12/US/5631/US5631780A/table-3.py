"""Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (1e10, 4.3792, 38.0585),
    2: (718.3334, 3.5144, 38.9286),
    3: (165.0567, 0.8728, 41.6509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.2674, -7.2667e-06, -7.077e-08, 2.6496e-10, -1.1454e-12),
    15: (1.9826, 2.1325e-05, 3.6943e-08, -1.7325e-11, 6.6039e-14),
}  # fmt: skip


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (60.5552, 2.0, 1.77279),  # 1
        (26.0329, 10.0, None),
        (143.5939, 4.0, 1.80384),
        (-547.582, d4, None),
        (33.7966, 1.7, 1.6935),  # 5
        (19.7272, 5.9, None),
        (58.5958, 14.0, 1.5168),
        (43.8608, 0.1, None),
        (29.9451, 9.2, 1.79631),
        (-51.9722, 0.1, None),  # 10
        (1599.6127, 1.5, 1.5186),
        (45.2198, 11.25, None),
        (-16.6289, 1.5, 1.86074),
        (46.1684, 7.0, 1.79631),
        (-34.7946, 0.1, None),  # 15
        (-348.5554, 6.0, 1.79668),
        (-30.465, 0.05, None),
        (-58.4044, 4.6, 1.7481),
        (-28.392, d19, None),  # 19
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
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
