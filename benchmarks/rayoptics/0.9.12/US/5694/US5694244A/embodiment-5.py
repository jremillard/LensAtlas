"""Zoom viewfinder, angular magnification 0.44 to 1.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8
    1: (1.5, 1.5, 15.45, 1.6),
    2: (1.65, 4.43, 8.94, 5.04),
    3: (1.5, 6.97, 2.45, 9.12),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001068, -1.85e-07, 0.0),
    5: (0.0, 0.000583, -8.82e-07, 0.0),
    6: (0.0, -5.1e-06, -1.262e-06, 0.0),
    8: (0.0, 0.0002257, 1.144e-06, 0.0),
    19: (0.0, -5.01e-05, -3.05e-07, 1.89e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.55, 1.49176),  # 1
        (0.0, d2, None),
        (33.227, 2.5, 1.49176),
        (-16.869, d4, None),
        (-8.803, 1.4, 1.58547),  # 5
        (13.496, d6, None),
        (13.873, 2.7, 1.49176),
        (-13.011, d8, None),
        (0.0, 0.2, 1.49176),
        (0.0, 19.9, None),  # 10
        (17.649, 2.0, 1.6668),
        (0.0, 0.8, None),
        (0.0, 0.4, 1.51633),
        (0.0, 0.0, None),
        (0.0, 0.4, 1.51633),  # 15
        (0.0, 4.4, None),
        (0.0, 34.14, 1.80518),
        (0.0, 3.15, None),
        (19.15, 2.6, 1.49176),
        (-46.906, 2.0, None),  # 20
        (0.0, 1.2, 1.49176),
        (0.0, 13.01, None),
        (0.0, 0.0, None),  # 23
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
out["fe"] = focal_length(build(table[12:20], first=13))
out["fo_1"] = focal_length(build(table[0:12], first=1))
table = rows(*POSITIONS[3])
out["fo_3"] = focal_length(build(table[0:12], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
