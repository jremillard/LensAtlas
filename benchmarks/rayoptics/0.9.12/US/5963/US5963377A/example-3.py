"""Zoom lens, 8 elements, 8.2 to 20.9 mm, f/3.61 to 6.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d11, d15, d19
    1: (7.492, 1.252, 1.5, 1.014169),
    2: (4.574, 0.754, 4.916, 1.017175),
    3: (0.533, 1.023, 8.687, 1.023655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.0012984, 7.1115e-05, -8.2696e-05, 1.417e-05, -1.3231e-06),
    6: (0.0, 0.0022699, 9.5246e-06, -4.9897e-05, 8.8097e-06, -9.2206e-07),
    12: (0.0, 0.0010377, -0.0002, 6.1465e-05, -6.8328e-06, 3.9082e-07),
    13: (0.0, -0.00044632, 6.4726e-06, -1.4339e-06, -1.4809e-07, -1.0771e-05),
    19: (0.0, 5.3029e-06, 4.8264e-10, -2.4088e-10, -1.6001e-13, 0.0),
}  # fmt: skip


def rows(d4, d11, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (82.152, 0.51, 1.85),  # 1
        (5.775, 0.72, None),
        (6.688, 1.7, 1.84666),
        (13.68, d4, None),
        (3.457, 1.3, 1.57885),  # 5
        (-42.701, 0.1, None),
        (-69.221, 1.1, 1.84666),
        (4.381, 0.55, None),
        (8.663, 1.1, 1.68893),
        (-6.568, 0.36, None),  # 10
        (0.0, d11, None),
        (-35.09, 1.15, 1.5834),
        (-6.027, 0.94, None),
        (-3.416, 0.287, 1.805),
        (89.446, d15, None),  # 15
        (0.0, 1.8, 1.5168),
        (0.0, 0.2, None),
        (0.0, 1.8, 1.6405),
        (-7.362, d19, None),  # 19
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
