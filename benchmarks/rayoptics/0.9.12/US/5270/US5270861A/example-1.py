"""Compact zoom lens for 35 mm film, f = 26.05 to 49.61 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5
    1: (6.51,),
    2: (9.37,),
    3: (12.49,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000654, -8.78e-05, 4.47e-05, -8.43e-06, 5.74e-07, 0.0),
    5: (-0.989, -0.000104, -6.91e-05, 1.16e-05, -1.05e-06, 4.68e-08, -8.06e-10),
    6: (-0.705, -2.97e-05, -3.43e-06, 1.25e-07, -3.07e-09, 3.98e-11, -2.22e-13),
}  # fmt: skip


def rows(d5):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-173.69, 1.4, 1.59452),  # 1
        (23.2558139535, 1.3, None),
        (0.0, 2.12, None),
        (60.11, 3.6, 1.49403),
        (-7.1428571429, d5, None),  # 5
        (-10.6382978723, 2.0, 1.53812),
        (1334.15, 35.53371, None),  # 7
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
out["front_f"] = focal_length(build(table[0:5], first=1))
out["rear_f"] = focal_length(build(table[5:7], first=6))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["front_bf"] = None  # this program cannot calculate it
print(json.dumps(out))
