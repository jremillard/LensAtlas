"""Zoom lens, 9 elements, 8.5 to 24 mm, f/2.8 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.43  # no value depends on it

POSITIONS = {  # d2, d8, d9, d18, d20
    1: (1.8, 22.48, 10.092, 10.657, 0.000508),
    2: (12.386, 11.894, 1.52, 19.228, 0.000716),
    3: (12.359, 11.921, 0.877, 19.871, 0.001218),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.359e-06, 6.936e-08, 0.0),
    10: (0.0, -0.0001306, -1.115e-07, -1.907e-08),
}  # fmt: skip


def rows(d2, d8, d9, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (32.665, 4.839, 1.48749),  # 1
        (970.454, d2, None),
        (23.841, 1.4, 1.757),
        (7.468, 4.317, None),
        (211.903, 1.3, 1.816),  # 5
        (22.881, 0.1, None),
        (10.596, 3.0, 1.84666),
        (14.926, d8, None),
        (0.0, d9, None),
        (9.846, 3.011, 1.58913),  # 10
        (-38.122, 0.1, None),
        (20.062, 3.0, 1.48749),
        (-14.152, 1.2, 1.84666),
        (-30.286, 0.985, None),
        (-131.386, 1.3, 1.801),  # 15
        (7.489, 1.515, None),
        (16.478, 2.114, 1.7552),
        (-137.956, d18, None),
        (0.0, 3.79, 1.51633),
        (0.0, d20, None),  # 20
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
