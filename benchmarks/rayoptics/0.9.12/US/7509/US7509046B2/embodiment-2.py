"""Relay finder for a single-lens reflex camera, embodiment 2. RayOptics 0.9.12.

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
    1: (7.66, 3.31),
    2: (5.48, 5.49),
    3: (9.81, 1.16),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-0.8405, 1.73e-05, 0.0),
    18: (84.0517, 1.64e-05, 0.0),
    20: (-0.6627, 4.5e-05, -1.81e-07),
}  # fmt: skip


def rows(d24, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (0.0, 10.0, 1.51633),  # 1
        (0.0, 22.8, 1.51633),
        (0.0, 10.8, 1.51633),
        (0.0, 8.92, None),
        (0.0, 7.88, None),  # 5
        (14.32, 4.64, 1.713),
        (484.25, 0.41, None),
        (15.5, 4.78, 1.804),
        (23.2, 2.07, None),
        (0.0, 0.75, None),  # 10
        (-15.23, 1.33, 1.84666),
        (10.3, 8.86, None),
        (312.27, 1.49, 1.71736),
        (27.57, 5.55, 1.804),
        (-22.16, 10.71, None),  # 15
        (0.0, 11.24, None),
        (31.04, 5.53, 1.52542),
        (-291.42, 10.67, None),
        (0.0, 11.0, None),
        (52.58, 3.05, 1.49236),  # 20
        (0.0, 0.0, None),
        (0.0, 4.14, None),
        (0.0, 1.0, 1.51633),
        (0.0, d24, None),
        (-14.33, 1.34, 1.84666),  # 25
        (75.22, 6.54, 1.60311),
        (-20.34, 0.5, None),
        (238.56, 3.8, 1.7859),
        (-37.8, d29, None),
        (40.09, 3.23, 1.834),  # 30
        (-797.23, -947.7228, None),  # 31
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
