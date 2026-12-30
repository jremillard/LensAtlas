"""Zoom lens, 7 elements, 28.97 to 96.5 mm, f/5.8 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (4.2, 9.81, 6.867195),
    2: (10.65, 5.25, 22.5097),
    3: (15.04, 2.3, 49.95579),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00015082, -1.9799e-06, 8.0553e-08, -7.0926e-09),
    11: (-1.0728, 7.487e-05, 3.7173e-07, -3.8027e-09, 4.3625e-11),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-39.0, 1.18, 1.80518),  # 1
        (-103.1705, 0.15, None),
        (22.2787, 2.7126, 1.51823),
        (-108.8075, d4, None),
        (0.0, 1.2, None),  # 5
        (-13.03, 1.8, 1.8061),
        (-325.7145, 4.25, 1.56732),
        (-13.1713, 0.2165, None),
        (52.6735, 2.9578, 1.48749),
        (-13.2575, d10, None),  # 10
        (-26.75, 2.2, 1.52542),
        (-29.5301, 3.5002, None),
        (-11.3172, 1.55, 1.804),
        (-92.1889, d14, None),  # 14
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
