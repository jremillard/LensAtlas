"""Zoom projection lens, 23.4 to 34.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d12, d22
    1: (9.1893, 28.0476, 26.3825, 0.9),
    2: (0.5, 1.0, 30.9454, 32.074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.86529, -1.98616e-05, 1.04606e-07, -4.13759e-10, 1.12382e-12, -1.35302e-15),
    4: (-4.3291, -1.46656e-06, 2.96844e-08, -3.1435e-10, 1.09785e-12, -1.73923e-15),
    21: (-65.86607, -1.32936e-05, 3.7704e-08, -1.1331e-10, 3.75335e-13, -3.7347e-16),
    22: (-7.91329, -8.43109e-06, 1.51489e-08, -3.51631e-11, 1.84823e-13, -1.61827e-16),
}  # fmt: skip


def rows(d8, d10, d12, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (41.69873, 2.6, 1.80518),  # 1
        (20.72632, 7.3389, None),
        (43.3722, 3.3, 1.52996),
        (23.93318, 11.2533, None),
        (-25.69109, 1.8983, 1.48749),  # 5
        (-268.94696, 1.5, None),
        (-202.20306, 5.0, 1.834),
        (-46.3916, d8, None),
        (82.55475, 4.0157, 1.834),
        (0.0, d10, None),  # 10
        (56.7807, 4.8519, 1.64769),
        (-825.1516, d12, None),
        (0.0, 1.8206, None),
        (-34.17057, 1.5, 1.7552),
        (-175.55047, 5.5439, None),  # 15
        (-100.03237, 1.7, 1.834),
        (37.6337, 5.9, 1.48749),
        (-75.91589, 0.63, None),
        (65.02211, 7.9998, 1.48749),
        (-38.56084, 0.6135, None),  # 20
        (-94.5781, 4.15, 1.52996),
        (-51.82303, d22, None),
        (56.4896, 5.8646, 1.48749),
        (-226.3227, 1.45, None),
        (0.0, 64.0, 1.84666),  # 25
        (0.0, 3.8, 1.51633),
        (0.0, 5.8, None),  # 27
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
