"""Zoom lens, 9 elements, 8 to 38 mm, f/2.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16
    1: (0.9, 22.3, 9.02, 1.91),
    2: (5.77, 17.26, 13.18, 0.6),
    3: (11.06, 12.14, 16.22, 0.47),
    4: (20.24, 2.91, 21.07, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -6.4631e-05, 1.0135e-06, 7.3294e-08),
    11: (0.0, 0.00016335, 1.9595e-06, 8.9576e-08),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (34.876, 1.0, 1.84666),  # 1
        (24.378, 3.24, 1.72916),
        (577.538, d3, None),
        (83.1, 0.9, 1.883),
        (8.898, 3.41, None),  # 5
        (-20.543, 0.8, 1.72916),
        (92.199, 0.79, None),
        (22.933, 2.35, 1.84666),
        (-117.115, d9, None),
        (9.483, 3.17, 1.58636),  # 10
        (-29.178, 0.1, None),
        (6.865, 2.22, 1.48749),
        (13.754, 1.49, 1.84666),
        (4.853, d14, None),
        (22.124, 2.8, 1.6968),  # 15
        (-48.024, d16, None),
        (0.0, 1.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.8, None),  # 20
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
