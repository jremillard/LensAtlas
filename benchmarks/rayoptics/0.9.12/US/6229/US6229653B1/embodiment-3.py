"""Telescope with zoom eyepiece, 8 to 20 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d13, d15
    1: (10.58, 10.7, 0.4, 18.82),
    2: (6.468, 23.83, 5.36, 4.842),
    3: (5.219, 34.311, 0.4, 0.571),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -3e-05, 3e-07, -1.8e-09, 1.8e-12, 1.7e-14),
}  # fmt: skip


def rows(d7, d10, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (59.2, 4.8, 1.51633),  # 1
        (-43.195, 1.8, 1.62004),
        (-158.49, 36.168, None),
        (0.0, 34.0, 1.56883),
        (0.0, 2.0, None),  # 5
        (0.0, 30.0, 1.56883),
        (0.0, d7, None),
        (-11.336, 2.8, 1.84666),
        (-7.6, 1.3, 1.51633),
        (17.179, d10, None),  # 10
        (-607.086, 1.6, 1.84666),
        (19.31, 9.72, 1.6968),
        (-19.31, d13, None),
        (26.266, 4.9, 1.49176),
        (-50.887, d15, None),  # 15
        (17.494, 2.5, 1.51633),
        (31.3, 14.9, None),  # 17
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
out["f_objective"] = focal_length(build(table[0:3], first=1))
out["f_eyepiece_1"] = focal_length(build(table[7:17], first=8))
table = rows(*POSITIONS[2])
out["f_eyepiece_2"] = focal_length(build(table[7:17], first=8))
table = rows(*POSITIONS[3])
out["f_eyepiece_3"] = focal_length(build(table[7:17], first=8))
print(json.dumps(out))
