"""Zoom lens, 7 elements, 8.04 to 22.8 mm, f/2.88 to 5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d8, d10, d13, d15
    1: (17.44, 0.62, 5.68, 1.85, 1.518021),
    2: (3.04, 0.36, 6.1, 8.1, 1.470795),
    3: (1.49, 0.29, 6.23, 9.84, 1.482013),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.54963, 0.00121177, -1.9542e-05, 4.86533e-07, -5.63819e-09),
    6: (-2.3255, -9.91472e-05, -4.7838e-06, -4.19265e-07, 1.01218e-08),
}  # fmt: skip


def rows(d4, d8, d10, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (58.708, 1.6, 1.882997),  # 1
        (6.061, 1.45, None),
        (9.198, 2.0, 1.805181),
        (30.26, d4, None),
        (0.0, 0.8, None),  # 5
        (10.872, 1.82, 1.80238),
        (-36.014, 1.51, 1.84666),
        (13.203, d8, None),
        (8.162, 2.35, 1.48749),
        (-9.376, d10, None),  # 10
        (-6.601, 2.0, 1.68378),
        (-3.983, 0.9, 1.882997),
        (-13.094, d13, None),
        (0.0, 2.5, 1.51633),
        (0.0, d15, None),  # 15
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
