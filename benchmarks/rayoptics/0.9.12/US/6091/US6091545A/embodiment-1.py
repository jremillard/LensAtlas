"""Zoom viewfinder with a mirrored-in frame. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8
    1: (1.5, 20.31, 14.68),
    2: (1.91, 9.06, 25.51),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -0.0003084, 2.982e-06),
    4: (0.0, -0.0004881, 2.188e-07),
    5: (0.0, -0.0002013, 0.0),
    8: (0.0, 9.833e-05, -3.877e-06),
    10: (0.0, 0.0002969, 0.0),
    13: (0.0, -0.0001085, 1.738e-07),
    18: (0.0, 1.082e-05, 2.536e-07),
}  # fmt: skip


def rows(d2, d4, d8):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.9, 1.49176),  # 1
        (0.0, d2, None),
        (66.9, 1.5, 1.49176),
        (8.36, d4, None),
        (13.04, 2.8, 1.49176),  # 5
        (-9.62, 0.2, None),
        (-14.51, 1.5, 1.58547),
        (-45.93, d8, None),
        (11.62, 3.5, 1.49176),
        (-40.42, 9.23, None),  # 10
        (0.0, 21.7, 1.49176),
        (0.0, 0.2, None),
        (12.68, 2.5, 1.49176),
        (25.71, 9.0, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.5, None),
        (703.05, 2.6, 1.49176),
        (-21.96, 0.0, None),  # 18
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
out["f_eyepiece"] = focal_length(build(table[12:18], first=13))
out["diopter"] = None  # this program cannot calculate it
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
