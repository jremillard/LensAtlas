"""Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d16
    1: (12.521, 1.0),
    2: (6.262, 3.598),
    3: (1.047, 6.197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.2692e-06, -3.1379e-08, 7.134e-11, 0.0, 0.0),
    2: (-0.4943, -3.8315e-06, -7.8162e-08, -1.5588e-11, 2.3954e-13, 0.0),
    10: (-3.6972, 0.00021313, -2.9179e-06, 1.7048e-08, -1.3996e-10, 8.0145e-13),
    11: (-7.1228, 0.00031121, -2.2787e-06, 6.8914e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (39.246, 2.2, 1.53116),  # 1
        (17.782, 6.747, None),
        (-63.838, 1.5, 1.801),
        (27.213, 6.296, None),
        (49.049, 5.2, 1.72825),  # 5
        (-74.58, d6, None),
        (23.537, 4.6, 1.63854),
        (-1900.229, 13.039, None),
        (0.0, 2.8, None),
        (-12.005, 1.2, 1.8322),  # 10
        (-18.458, 1.474, None),
        (-14.9, 1.3, 1.76182),
        (-135.656, 4.8, 1.59522),
        (-15.82, 0.2, None),
        (208.758, 7.2, 1.497),  # 15
        (-19.13, d16, None),
        (53.418, 3.8, 1.62041),
        (-2354.845, 6.0, None),
        (0.0, 25.75, 1.5168),
        (0.0, 3.35, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
