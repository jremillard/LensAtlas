"""Zoom lens, 16 elements, 18.7 to 67.9 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.94  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29
    1: (2.98, 15.5, 0.98, 11.77, 38.100142),
    2: (15.56, 7.83, 6.94, 5.82, 44.051919),
    3: (31.36, 2.84, 10.68, 2.07, 47.793151),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (14.4398, 2.5511e-05, -7.9835e-09, -2.6853e-10, 2.206e-13),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (128.208, 1.8, 1.84666),  # 1
        (62.167, 6.8, 1.64),
        (7839.7782, 0.1, None),
        (42.7904, 5.3, 1.713),
        (95.6571, d5, None),  # 5
        (110.5079, 0.08, 1.55389),
        (55.0277, 1.2, 1.804),
        (11.3585, 5.9, None),
        (-23.6967, 0.9, 1.804),
        (45.6574, 0.3, None),  # 10
        (29.9481, 4.1, 1.79504),
        (-22.3485, 0.8, None),
        (-15.5733, 0.8, 1.804),
        (-28.1711, d14, None),
        (58.1769, 0.8, 1.8044),  # 15
        (15.8142, 3.2, 1.49782),
        (-68.9654, 0.1, None),
        (21.2876, 3.1, 1.48749),
        (-36.772, d19, None),
        (-344.6416, 2.2, 1.84666),  # 20
        (-26.9474, 0.28, None),
        (-21.8702, 1.0, 1.83481),
        (54.7759, d23, None),
        (-1292.7371, 4.8, 1.49782),
        (-19.1593, 0.1, None),  # 25
        (54.2606, 4.7, 1.49782),
        (-32.1957, 1.1, None),
        (-21.8468, 1.1, 1.80518),
        (-59.8511, d29, None),  # 29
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
