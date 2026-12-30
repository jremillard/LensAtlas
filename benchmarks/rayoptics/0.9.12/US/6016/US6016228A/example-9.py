"""Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.061. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d21
    1: (1.0, 21.994, 15.439, 3.903, 2.0, 1.289983),
    2: (10.623, 12.372, 7.106, 10.222, 4.014, 1.29007),
    3: (19.994, 3.0, 1.5, 12.287, 7.555, 1.289521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 4.3107e-05, -1.595e-07, 3.2657e-09, -2.6829e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (47.9309, 4.1132, 1.6968),  # 1
        (304.2787, d2, None),
        (59.1093, 1.2594, 1.60311),
        (15.9873, 4.7799, None),
        (490.2684, 1.4164, 1.51633),  # 5
        (13.5482, 6.0175, None),
        (16.319, 2.976, 1.84666),
        (20.7246, d8, None),
        (0.0, d9, None),
        (31.1535, 5.514, 1.72916),  # 10
        (-18.5118, 0.0831, None),
        (-17.3577, 0.8, 1.84666),
        (-79.0486, d13, None),
        (47.4747, 3.5, 1.56384),
        (-23.9047, d15, None),  # 15
        (0.0, 21.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.0, 1.51),
        (0.0, 1.0, None),
        (0.0, 0.8, 1.523),  # 20
        (0.0, d21, None),  # 21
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
