"""Wide-angle lens with near focusing, 10 elements, 24.7 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (1e10, 4.1653, 38.0559),
    2: (716.7127, 3.3181, 38.9094),
    3: (171.1088, 0.8825, 41.4333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.3, -1.727e-06, 3.0052e-09, -5.5613e-11, 4.2494e-14),
    15: (1.0, 2.0226e-05, 2.4437e-08, 1.5914e-11, -1.002e-13),
}  # fmt: skip


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (53.8892, 2.0, 1.79668),  # 1
        (26.4283, 9.8, None),
        (78.2844, 4.0, 1.79504),
        (316.8005, d4, None),
        (42.5003, 1.7, 1.65844),  # 5
        (18.365, 8.65, None),
        (84.3933, 12.5, 1.5168),
        (150.762, 0.1, None),
        (32.5889, 10.0, 1.84042),
        (-61.7517, 0.1, None),  # 10
        (429.1414, 1.5, 1.4645),
        (30.678, 11.75, None),
        (-17.7566, 1.5, 1.86074),
        (61.7448, 5.5, 1.80454),
        (-36.7975, 0.1, None),  # 15
        (-1632.152, 6.5, 1.77279),
        (-29.09, 0.1, None),
        (-51.6118, 4.2, 1.713),
        (-28.57, d19, None),  # 19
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
