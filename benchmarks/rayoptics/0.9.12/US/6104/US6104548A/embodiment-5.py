"""Zoom lens, 8 elements, 5.15 to 12.12 mm, f/2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d6, d7, d15, d17
    1: (3.18, 11.56, 5.92, 1.0, 2.283058),
    2: (13.45, 1.29, 1.55, 5.36, 2.284159),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000201, -6.716e-07, -5.13e-10, -1.396e-10),
}  # fmt: skip


def rows(d2, d6, d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (93.483, 1.6, 1.51633),  # 1
        (279.352, d2, None),
        (-202.847, 1.0, 1.804),
        (6.116, 2.09, None),
        (9.395, 1.9, 1.6727),  # 5
        (28.2, d6, None),
        (0.0, d7, None),
        (26.334, 1.6, 1.83481),
        (-26.636, 0.15, None),
        (6.569, 2.3, 1.713),  # 10
        (72.494, 0.15, None),
        (-75.741, 2.87, 1.84666),
        (4.789, 0.72, None),
        (14.872, 2.1, 1.804),
        (-17.513, d15, None),  # 15
        (0.0, 5.0, 1.51633),
        (0.0, d17, None),  # 17
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:2], first=1))
out["fg2"] = focal_length(build(table[2:6], first=3))
out["fg3"] = focal_length(build(table[7:15], first=8))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
