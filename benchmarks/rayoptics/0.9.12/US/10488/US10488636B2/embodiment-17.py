"""Projection zoom lens 13 to 19.6 mm, embodiment 17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27, d29
    1: (7.78, 11.26, 14.58, 1.15, 32.048, -0.0004),
    2: (10.25, 4.03, 12.74, 1.6, 38.155, -0.0004),
    3: (10.79, 1.24, 8.15, 1.97, 44.569, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 0.0001089, -2.1545e-07, 3.4221e-10, -5.1419e-14, -6.0438e-16, 1.0157e-18, -4.7724e-22),
    4: (0.0, 9.763e-05, -8.6404e-08, -1.6528e-10, 7.2022e-13, 1.4422e-15, -5.5255e-18, 4.29e-21),
    26: (0.0, -1.3573e-05, 9.3515e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    27: (-0.0233, 1.4683e-05, 7.3409e-08, -2.9796e-10, 1.0532e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (44.24, 2.0, 1.834),  # 1
        (27.089, 6.82, None),
        (-28.909, 4.11, 1.53159),
        (-41.619, 5.15, None),
        (232.358, 2.0, 1.84666),  # 5
        (31.359, d6, None),
        (100.871, 6.31, 1.74077),
        (-41.788, 0.3, None),
        (-67.854, 1.5, 1.497),
        (24.445, 6.08, None),  # 10
        (-306.482, 6.2, 1.64769),
        (-19.724, 1.5, 1.7725),
        (900.463, d13, None),
        (54.428, 5.1, 1.72),
        (194.638, d15, None),  # 15
        (27.383, 4.15, 1.6935),
        (143.103, 6.34, None),
        (17.843, 4.45, 1.497),
        (-2202.465, 0.3, None),
        (0.0, d20, None),  # 20
        (562.52, 1.3, 1.834),
        (10.645, 4.83, 1.48749),
        (-206.486, 2.56, None),
        (-15.873, 1.6, 1.816),
        (-31.921, 0.3, None),  # 25
        (80.506, 4.34, 1.497),
        (-17.9, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, d29, None),  # 29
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
