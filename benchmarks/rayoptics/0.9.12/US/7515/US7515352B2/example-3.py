"""Zoom lens, 13 elements, 6.51 to 30.717 mm, f/3.61 to 4.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.33  # no value depends on it

POSITIONS = {  # d10, d15, d21, d28, d32
    1: (1.1995, 12.28609, 8.98739, 2.97987, 0.699706),
    2: (8.2821, 5.20376, 3.72664, 8.24053, 0.699877),
    3: (12.28587, 1.19964, 3.98937, 7.97793, 0.699925),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (2.6749, 2.0272e-05, 1.3958e-07, 1.7694e-11, 8.1589e-12),
    12: (-2.9761, 0.00026998, 0.0, 0.0, 0.0),
    18: (-16.8053, 6.8182e-05, -2.9596e-06, 2.0711e-08, 0.0),
    23: (-62.0236, -0.00082358, 5.9318e-05, -2.5454e-06, 4.5046e-08),
}  # fmt: skip


def rows(d10, d15, d21, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (27.0714, 1.0, 1.84666),  # 1
        (10.8124, 3.1, None),
        (0.0, 6.0, 1.804),
        (0.0, 0.0, 1.804),
        (0.0, 6.0, 1.804),  # 5
        (0.0, 0.2, None),
        (88.3161, 2.1, 1.62263),
        (-20.7757, 0.2, None),
        (17.3587, 2.2, 1.49782),
        (-121.58, d10, None),  # 10
        (-21.8799, 0.8, 1.8208),
        (9.5495, 1.1, None),
        (-10.0479, 0.8, 1.754998),
        (11.2226, 1.8, 1.84666),
        (-20.5128, d15, None),  # 15
        (0.0, 0.2, None),
        (7.4197, 2.2, 1.62263),
        (-32.4532, 0.2, None),
        (7.3179, 2.3, 1.603001),
        (-8.184, 0.8, 1.882997),  # 20
        (5.5046, d21, None),
        (7.34, 2.7, 1.51633),
        (-19.677, 0.2, None),
        (11.5934, 2.8, 1.49782),
        (-7.3626, 0.8, 1.882997),  # 25
        (7.6006, 0.9, None),
        (8.9259, 1.8, 1.48749),
        (362.069, d28, None),
        (0.0, 1.65, 1.54437),
        (0.0, 0.5, None),  # 30
        (0.0, 0.5, 1.51633),
        (0.0, d32, None),  # 32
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
