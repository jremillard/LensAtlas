"""Zoom projection lens, 23.5 to 31.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d11, d13, d20
    1: (15.5294, 30.14, 1.8594, 7.6954, 0.9),
    2: (10.6048, 15.8585, 11.6223, 1.4507, 16.5878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (8.29005, -1.53525e-05, 1.99375e-08, -1.17593e-10, 3.26386e-13, -8.32741e-16),
    4: (-1.97476, -5.03956e-06, 7.92029e-09, 5.34636e-11, -3.42798e-13, 4.21247e-16),
    19: (36.85349, -1.97384e-05, -3.50105e-08, 7.16275e-11, -3.50947e-13, 6.96058e-16),
    20: (-1.0498, -1.58375e-05, -2.47872e-08, 3.79764e-11, -1.56452e-13, 3.253e-16),
}  # fmt: skip


def rows(d6, d8, d11, d13, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (63.30264, 2.4, 1.84666),  # 1
        (29.06773, 4.5021, None),
        (57.58216, 2.2, 1.52996),
        (28.1121, 6.7695, None),
        (-55.43384, 2.2, 1.48749),  # 5
        (65.18485, d6, None),
        (99.88649, 5.4242, 1.834),
        (-78.02861, d8, None),
        (48.02402, 4.2979, 1.834),
        (159.69401, 22.671, None),  # 10
        (0.0, d11, None),
        (-36.77684, 1.5, 1.7552),
        (-205.53931, d13, None),
        (-123.70149, 1.5, 1.834),
        (27.93362, 5.7, 1.60311),  # 15
        (-236.54179, 0.15, None),
        (53.57628, 10.074, 1.48749),
        (-31.5691, 0.15, None),
        (-299.47998, 4.1373, 1.52996),
        (-78.88286, d20, None),  # 20
        (91.59604, 4.5, 1.48749),
        (-221.5602, 1.45, None),
        (0.0, 55.0, 1.84666),
        (0.0, 3.8, 1.51633),
        (0.0, 8.5949, None),  # 25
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
print(json.dumps(out))
