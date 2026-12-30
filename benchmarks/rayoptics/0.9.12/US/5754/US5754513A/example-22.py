"""Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1  # not given in the patent
EPD = 0.16  # no value depends on it
DISTANCE = 11.779  # of the object

POSITIONS = {  # d2, d4, d5
    1: (12.5, 1.83, 0.6),
    2: (3.855, 1.649, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.55696, -0.001387, -0.0002059, -5.0433e-06, -7.197e-07),
    4: (-12.741, 0.0025378, -0.00011093, 1.24e-05, -2.7403e-07),
}  # fmt: skip


def rows(d2, d4, d5):
    """Surfaces 1 to 5: radius (0 is flat), thickness, index."""
    return [
        (-7.696, 2.0, 1.51455),  # 1
        (-7.626, d2, None),
        (2.18, 3.1, 1.49446),
        (-3.775, d4, None),
        (0.0, d5, 1.58),  # 5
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
