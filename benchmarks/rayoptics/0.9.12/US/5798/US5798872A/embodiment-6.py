"""Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16
    1: (1.76145, 11.79949, 8.01872, 1.10574),
    2: (9.00185, 4.55909, 5.89329, 3.23118),
    3: (11.55882, 2.00212, 1.42966, 7.6948),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.0001776, -3.08e-06, 1.6998e-09),
    11: (0.0, -0.00035982, -2.9379e-07, -8.1428e-08),
}  # fmt: skip


def rows(d2, d7, d10, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (25.273, 4.0, 1.34139),  # 1
        (-133.2543, d2, None),
        (47.88, 1.0, 1.7725),
        (5.8314, 3.6769, None),
        (-39.1283, 1.0, 1.48749),  # 5
        (16.9614, 2.4, 1.80518),
        (-396.4755, d7, None),
        (0.0, 1.0, None),
        (-21.8233, 1.0, 1.58423),
        (-35.4237, d10, None),  # 10
        (7.4903, 4.1749, 1.6779),
        (-37.9091, 0.266, None),
        (21.8535, 1.0, 1.84666),
        (6.5502, 0.8174, None),
        (18.8072, 2.2, 1.7725),  # 15
        (-23.5069, d16, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.1, 1.51633),
        (0.0, 4.22, 1.617),  # 20
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.2, None),  # 23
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
