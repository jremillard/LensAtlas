"""Reproduction lens, 10 elements, 22.493 to 25.6 mm, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d14, d20
    1: (5.4371, 9.4, 35.0, 30.94941),
    2: (12.1688, 6.693, 30.975, 30.94936),
    3: (34.6135, 2.361, 12.867, 30.94941),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 0.00020919, 2.08e-06, 2e-08, -5.73e-10, 6.2801e-12),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (22.996, 1.421, 1.717),  # 1
        (11.336, 2.5, None),
        (91.467, 1.184, 1.717),
        (13.911, 2.5, None),
        (13.605, 2.132, 1.65446),  # 5
        (23.405, d6, None),
        (11.398, 2.882, 1.4931),
        (-31.388, 1.769, None),
        (44.532, 2.5, 1.584),
        (91.14, 2.0, None),  # 10
        (-33.272, 1.863, 1.834),
        (30.531, 0.553, None),
        (-177.983, 2.527, 1.51742),
        (-15.058, d14, None),
        (81.786, 3.0, 1.5168),  # 15
        (-39.39, 0.12, None),
        (46.028, 3.2, 1.5168),
        (-23.423, 1.0, None),
        (-24.0, 1.0, 1.84666),
        (-93.001, d20, None),  # 20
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
