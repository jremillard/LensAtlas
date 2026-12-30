"""Zoom lens, 14 elements, 22.6 to 78 mm, f/4.1 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d21, d26
    1: (1.845, 9.859, 5.3, 31.697605),
    2: (12.466, 4.319, 1.467, 46.456392),
    3: (19.246, 2.0, 1.0, 49.719469),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, 3.3e-05, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 3.3e-05, 0.0, 0.0, 0.0, 0.0),
    24: (0.0, -0.00010469, -3.4301e-07, -5.3437e-10, -1.4584e-11, -7.5981e-16),
}  # fmt: skip


def rows(d5, d13, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (122.692, 1.3, 1.8335),  # 1
        (51.521, 6.55, 1.58913),
        (-185.231, 0.1, None),
        (27.634, 4.25, 1.713),
        (57.348, d5, None),  # 5
        (51.452, 1.1, 1.8042),
        (10.185, 4.4, None),
        (-30.276, 0.95, 1.7545),
        (20.585, 0.3, None),
        (16.78, 3.7, 1.75),  # 10
        (-38.497, 0.94, None),
        (-14.318, 1.3, 1.6968),
        (-47.972, d13, None),
        (0.0, 0.5, None),
        (32.322, 1.5, 1.62041),  # 15
        (-24.847, 0.5, None),
        (-24.847, 1.31, 1.62041),
        (-24.706, 0.11, None),
        (24.077, 4.71, 1.51742),
        (-12.877, 1.36, 1.80741),  # 20
        (133.539, d21, None),
        (35.194, 4.82, 1.51823),
        (-17.079, 1.47, None),
        (-125.833, 0.1, 1.5179),
        (-56.309, 1.4, 1.805),  # 25
        (39.727, d26, None),  # 26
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
