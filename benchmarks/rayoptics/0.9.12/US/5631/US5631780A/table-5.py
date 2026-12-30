"""Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d18
    1: (1e10, 3.7539, 37.8953),
    2: (716.8762, 2.9035, 38.753),
    3: (174.8345, 0.516, 41.2381),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0556, -9.09e-06, -7.0915e-08, 2.2572e-10, -1.0047e-12),
    14: (2.5739, 2.396e-05, 4.4206e-08, -5.2696e-11, 1.3795e-13),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (52.4425, 2.0, 1.77279),  # 1
        (24.8438, 9.0, None),
        (58.3318, 4.0, 1.80384),
        (143.0601, d4, None),
        (45.9683, 1.7, 1.6935),  # 5
        (18.7862, 7.6382, None),
        (35.0831, 14.0, 1.5168),
        (24.1314, 9.2, 1.84042),
        (-86.9583, 0.1, None),
        (228.8726, 1.5, 1.4645),  # 10
        (45.2843, 11.25, None),
        (-17.9486, 1.5, 1.86074),
        (92.0102, 4.7, 1.79631),
        (-36.499, 0.1, None),
        (-341.2686, 6.0, 1.7481),  # 15
        (-28.5847, 0.05, None),
        (-68.7799, 5.0, 1.713),
        (-28.1497, d18, None),  # 18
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
