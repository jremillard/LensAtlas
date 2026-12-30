"""Zoom lens, 16 elements, 24.7 to 82.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d16, d25, d31
    1: (1.7, 11.906, 5.5, 37.865852),
    2: (18.666, 4.669, 1.9, 53.20234),
    3: (29.33, 0.8, 0.9, 65.570487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, -3.2952935e-05, -5.8537869e-08, -3.6719645e-11, -1.4027703e-12, 9.0905939e-15),
}  # fmt: skip


def rows(d5, d16, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (186.032, 2.0, 1.8335),  # 1
        (86.957, 5.2, 1.618),
        (9763.718, 0.1, None),
        (46.687, 5.4, 1.6968),
        (127.681, d5, None),  # 5
        (53.619, 1.2, 1.878),
        (14.156, 4.2, None),
        (-4745.859, 1.2, 1.878),
        (63.162, 1.9, None),
        (-37.678, 2.2, 1.8335),  # 10
        (-20.408, 1.1, 1.7545),
        (167.378, 0.2, None),
        (40.426, 2.4, 1.75),
        (-113.355, 1.7, None),
        (-21.876, 1.1, 1.7545),  # 15
        (-33.148, d16, None),
        (0.0, 1.0, None),
        (37.574, 3.0, 1.51728),
        (-73.279, 0.12, None),
        (36.48, 2.8, 1.691),  # 20
        (83.717, 1.4, None),
        (79.292, 1.8, 1.713),
        (866.686, 2.2, None),
        (-26.948, 1.3, 1.84666),
        (-67.63, d25, None),  # 25
        (32.551, 5.1, 1.5168),
        (-30.342, 4.0, None),
        (1085.529, 1.2, 1.80741),
        (39.413, 2.5, None),
        (349.868, 2.5, 1.618),  # 30
        (-97.537, d31, None),  # 31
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
