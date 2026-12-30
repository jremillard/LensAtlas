"""Zoom lens, 9 elements, 36 to 102 mm, f/3.57 to 10.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d17
    1: (14.516, 0.467739),
    2: (5.677, 23.93033),
    3: (0.426, 63.414962),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.58663e-07, -1.82071e-09, -1.59764e-09),
    5: (0.0, -3.55818e-06, 9.41893e-08, 5.63982e-09),
    10: (0.0, 1.7705e-05, 1.72229e-07, -3.04356e-10),
}  # fmt: skip


def rows(d10, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (28.444, 2.32, 1.80518),  # 1
        (86.261, 1.81, None),
        (-34.563, 3.93, 1.835),
        (186.174, 4.41, None),
        (50.424, 2.5, 1.51823),  # 5
        (-15.427, 0.5, None),
        (-13.214, 1.18, 1.80518),
        (-209.816, 0.42, None),
        (96.471, 2.0, 1.835),
        (-18.001, d10, None),  # 10
        (-75.796, 3.0, 1.5927),
        (-24.655, 1.43, None),
        (-56.269, 1.15, 1.7725),
        (101.682, 6.3, None),
        (-14.897, 1.6, 1.7725),  # 15
        (158.079, 5.5, 1.84666),
        (-51.777, d17, None),  # 17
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
