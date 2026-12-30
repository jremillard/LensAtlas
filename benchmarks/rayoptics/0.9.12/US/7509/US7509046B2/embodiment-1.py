"""Relay finder for a single-lens reflex camera, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d24, d29
    1: (7.68, 3.36),
    2: (5.5, 5.54),
    3: (9.84, 1.2),
}

ASPHERES = {  # surface: K, A4
    6: (0.1155, 6.48e-06),
    17: (-0.8404, 1.39e-05),
    18: (84.0521, 1.29e-05),
    20: (-0.6627, 3.05e-05),
}  # fmt: skip


def rows(d24, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (0.0, 10.0, 1.51633),  # 1
        (0.0, 22.8, 1.51633),
        (0.0, 10.8, 1.51633),
        (0.0, 8.92, None),
        (0.0, 7.88, None),  # 5
        (14.94, 4.72, 1.6935),
        (200.43, 0.44, None),
        (14.06, 4.81, 1.804),
        (25.38, 2.09, None),
        (0.0, 0.75, None),  # 10
        (-14.5, 1.1, 1.84666),
        (10.42, 8.92, None),
        (300.05, 1.6, 1.71736),
        (26.5, 5.46, 1.804),
        (-22.88, 10.71, None),  # 15
        (0.0, 11.22, None),
        (30.04, 5.55, 1.52542),
        (-276.45, 10.67, None),
        (0.0, 11.0, None),
        (56.07, 3.05, 1.52542),  # 20
        (0.0, 0.0, None),
        (0.0, 4.14, None),
        (0.0, 1.0, 1.51633),
        (0.0, d24, None),
        (-14.71, 1.37, 1.84666),  # 25
        (66.77, 6.56, 1.60311),
        (-20.0, 0.5, None),
        (244.69, 3.62, 1.7859),
        (-39.79, d29, None),
        (37.55, 3.3, 1.834),  # 30
        (0.0, -986.8647, None),  # 31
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
out["fA"] = focal_length(build(table[24:31], first=25))
out["diopter_1"] = None  # this program cannot calculate it
out["diopter_2"] = None  # this program cannot calculate it
out["diopter_3"] = None  # this program cannot calculate it
print(json.dumps(out))
