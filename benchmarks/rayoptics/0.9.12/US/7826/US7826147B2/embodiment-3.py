"""Zoom projection lens, 14 elements, 30.3 to 48.7 mm, f/2 to 2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it
DISTANCE = 3000.0  # of the object

POSITIONS = {  # d10, d12, d16, d24, d30
    1: (50.57, 10.436, 23.816, 12.321, 10.167),
    2: (19.837, 33.035, 16.487, 20.286, 10.167),
    3: (0.5, 57.468, 7.036, 28.593, 10.167),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 4.90318e-06, -3.5252e-09, 7.44657e-11, -2.05527e-13, 2.8578e-16),
    6: (0.0, -5.04603e-06, -7.75851e-09, 5.56694e-11, -1.76811e-13, 2.15243e-16),
}  # fmt: skip


def rows(d10, d12, d16, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (33.60994, 5.0, 1.84666),  # 1
        (24.37065, 9.247, None),
        (37.83295, 5.0, 1.84666),
        (28.77573, 6.287, None),
        (135.74126, 3.2, 1.52996),  # 5
        (39.06482, 11.477, None),
        (-25.74861, 5.0, 1.7725),
        (-34.67766, 0.5, None),
        (1065.50402, 6.515, 1.834),
        (-70.81837, d10, None),  # 10
        (83.46965, 5.722, 1.804),
        (-34832.4803, d12, None),
        (-91.54637, 2.0, 1.762),
        (33.88902, 6.098, 1.84666),
        (-284.01886, 1.971, None),  # 15
        (0.0, d16, None),
        (-260.04137, 2.0, 1.7847),
        (34.486, 9.321, 1.48749),
        (-30.98326, 1.098, None),
        (-27.3642, 2.0, 1.6668),  # 20
        (74.87496, 6.187, 1.48749),
        (-69.32387, 0.5, None),
        (139.01219, 8.664, 1.497),
        (-39.89731, d24, None),
        (76.7362, 5.07, 1.84666),  # 25
        (736.82336, 2.5, None),
        (0.0, 43.0, 1.5168),
        (0.0, 5.0, None),
        (0.0, 23.0, 1.80518),
        (0.0, d30, None),  # 30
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
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_3"] = focus(lens)
print(json.dumps(out))
