"""Zoom projector lens 100 to 200 mm, F/4.7, with plastic aspheres, for a flat display. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (93.7356, 4.3519),
    2: (1.3292, 96.7583),
    3: (40.9319, 41.2436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.0, 8.3552e-08, -5.7211e-12, -4.7404e-16, 6.1784e-19, 5.4553e-23, -4.9177e-26),
    3: (-12.0, 5.9179e-08, 2.9478e-11, 2.3708e-15, -3.2984e-19, -9.8003e-23, -7.0219e-29),
    4: (0.0, 3.5589e-07, 1.667e-11, 1.0435e-15, 3.105e-19, -5.7773e-23, 4.27e-26),
    7: (0.0, -1.9572e-07, -6.8472e-11, 9.873e-18, -7.6654e-18, -1.8888e-21, 1.1968e-24),
    8: (0.0, -2.0992e-07, -3.5773e-11, -1.674e-14, 3.0802e-20, 1.0427e-21, -2.0784e-25),
    11: (-1.0, 1.9869e-08, -1.2166e-10, -3.7602e-14, -7.4682e-18, -7.1816e-22, 3.3144e-25),
    12: (0.0, -2.805e-07, -1.861e-11, -6.1007e-15, -3.0983e-18, -5.5898e-22, 6.5688e-26),
    13: (-1.0, -7.2624e-08, 1.6029e-11, 7.8577e-15, 3.89e-18, 1.4224e-21, 4.1318e-25),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.0, None),  # 1
        (129.749, 14.5, 1.59495),
        (1639.067, 0.15436, None),
        (-657.8899, 5.0, 1.49354),
        (60.8125, 61.11412, None),  # 5
        (-54.2323, 8.3, 1.49354),
        (-79.2724, d7, None),
        (88.6338, 22.36147, 1.49354),
        (-165.1153, 18.59682, None),
        (-98.9888, 9.0, 1.59495),  # 10
        (138.3304, 8.11547, None),
        (146.5779, 24.77029, 1.49354),
        (-73.4081, d13, None),
        (0.0, 5.0, 1.52458),
        (0.0, -100.0, None),  # 15
        (0.0, 275.00021, None),  # 16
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
