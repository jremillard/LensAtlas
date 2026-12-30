"""Compact zoom lens for 35 mm film, f = 38.8 to 68.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d9
    1: (2.882, 13.935, 11.0983),
    2: (1.709, 11.205, 20.4615),
    3: (0.4, 8.84, 34.897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -3.745e-05, -2.177e-07, 2.162e-09, -4.515e-12, -1.463e-13, 3.018e-16),
    3: (0.0, -8.042e-05, -3.442e-07, -3.732e-10, 1.163e-11, 3.655e-13, -6.877e-15),
    6: (0.0, 2.698e-05, -8.546e-07, 1.232e-08, 5.41e-12, -5.623e-12, 6.274e-14),
    9: (0.0, -1.592e-05, 5.291e-07, -8.063e-09, 9.649e-12, 5.651e-13, -3.282e-15),
}  # fmt: skip


def rows(d2, d6, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-18.804, 1.3, 1.59529),  # 1
        (117.174, d2, None),
        (16.353, 3.9, 1.49354),
        (-34.328, 0.57, None),
        (44.251, 3.4, 1.49354),  # 5
        (-55.618, d6, None),
        (0.0, 7.249, None),
        (-9.801, 1.93, 1.49354),
        (-24.687, d9, None),  # 9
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
