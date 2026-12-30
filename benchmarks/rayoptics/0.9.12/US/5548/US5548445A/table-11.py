"""Zoom lens for a video camera, 11 elements, 3.5 to 40.76 mm, f/1.82 to 1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.338, 17.663, 5.379, 0.102, 3.714098),
    2: (11.588, 6.413, 0.741, 4.74, 3.620932),
    3: (16.338, 1.663, 4.323, 1.158, 2.831952),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.7676626, 5.696264e-05, -2.6435267e-07, 5.86219e-09, 3.1310915e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (34.6363, 0.915, 1.84666),  # 1
        (19.6247, 5.319, 1.63854),
        (-458.2127, 0.0675, None),
        (20.4176, 2.4687, 1.63854),
        (66.4406, d5, None),  # 5
        (84.7363, 0.615, 1.72),
        (5.8535, 2.4975, None),
        (-9.7078, 0.5925, 1.72),
        (6.75, 1.6575, 1.80518),
        (3811.8043, d10, None),  # 10
        (0.0, 1.4325, None),
        (16.5615, 3.0, 1.58913),
        (-9.1847, 0.3825, None),
        (-7.6104, 1.0125, 1.84666),
        (-12.8442, d15, None),  # 15
        (37.4579, 1.7175, 1.62041),
        (-20.7303, d17, None),
        (10.6997, 0.8025, 1.8061),
        (6.566, 0.6075, None),
        (10.9574, 2.415, 1.51823),  # 20
        (-20.0065, 1.0, None),
        (0.0, 5.0, 1.51633),
        (0.0, d23, None),  # 23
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
