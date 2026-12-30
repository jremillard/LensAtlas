"""Zoom lens, 10 elements, 2.50881 to 7.49747 mm, f/2.6859 to 4.5092. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.13  # no value depends on it

POSITIONS = {  # d9, d15, d17
    1: (11.53831, 1.10008, 1.0863),
    2: (5.32706, 4.40521, 4.0001),
    3: (0.89925, 1.29951, 11.52593),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0013839, -4.9944e-06, -3.2538e-06),
    11: (0.0, -0.001193, -2.3404e-05, -8.1742e-06),
    19: (0.0, -0.00013986, -0.00015479, 1.5996e-05),
}  # fmt: skip


def rows(d9, d15, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (69.3459, 0.7, 1.8061),  # 1
        (4.6083, 1.7, None),
        (0.0, 6.8, 1.8061),
        (0.0, 0.15, None),
        (54.82, 2.2, 1.71736),  # 5
        (-8.5, 0.7, 1.8061),
        (8.4123, 0.35, None),
        (8.8098, 1.4, 1.71736),
        (131.4438, d9, None),
        (0.0, 0.0, None),  # 10
        (3.6905, 1.8, 1.6935),
        (6.9, 0.7, 1.84666),
        (3.5205, 0.6, None),
        (41.406, 1.5, 1.48749),
        (-7.873, d15, None),  # 15
        (7.3983, 1.4, 1.48749),
        (22.6658, d17, None),
        (0.0, 4.0, None),
        (8.8186, 1.8, 1.6935),
        (-6.0, 0.7, 1.84666),  # 20
        (24.3642, 0.7, None),
        (0.0, 0.6, 1.51633),
        (0.0, 1.0, None),  # 23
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
