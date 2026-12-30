"""Zoom lens, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d18, d22
    1: (0.17, 2.46, 0.72, 0.17, 0.8227982),
    2: (1.59, 1.04, 0.34, 0.55, 0.8148984),
    3: (2.53, 0.1, 0.72, 0.17, 0.8361933),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.36277, 0.0170026, 0.000508443, 0.0),
    17: (-0.00202067, -0.0369901, 0.0118705, 0.0),
    18: (-18.4083, 0.0152775, 0.0253454, 0.0),
    20: (-41.1618, 0.302257, -0.340681, 0.161989),
}  # fmt: skip


def rows(d6, d11, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (16.869, 0.17, 1.846659),  # 1
        (4.043, 0.04, None),
        (4.223, 0.91, 1.696797),
        (-13.739, 0.04, None),
        (3.05, 0.54, 1.804),  # 5
        (8.666, d6, None),
        (7.481, 0.12, 1.882997),
        (0.965, 0.48, None),
        (-1.187, 0.12, 1.603112),
        (1.528, 0.42, 1.846659),  # 10
        (-34.635, d11, None),
        (1.43, 0.54, 1.583126),
        (14.198, 0.17, None),
        (0.0, d14, None),
        (1.662, 0.12, 1.922862),  # 15
        (0.954, 0.0, None),
        (0.95, 0.76, 1.6691),
        (-3.568, d18, None),
        (-10.33, 0.12, 1.6691),
        (2.322, 0.18, None),  # 20
        (0.0, 0.85, 1.51633),
        (0.0, d22, None),  # 22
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
