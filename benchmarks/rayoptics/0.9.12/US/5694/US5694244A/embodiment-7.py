"""Zoom viewfinder, angular magnification 0.42 to 1.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (1.5, 1.5, 16.05, 1.5),
    2: (1.7, 5.27, 9.47, 4.11),
    3: (1.5, 7.27, 2.4, 9.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 6.5e-05, 1.28e-08, 0.0),
    5: (0.0, 0.000787, -5.246e-06, 0.0),
    7: (0.0, 3.5e-05, 8.14e-06, 0.0),
    10: (0.0, 0.000157, 6.93e-06, 0.0),
    21: (0.0, -5.97e-05, -2.93e-08, 2.84e-10),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.55, 1.49176),  # 1
        (0.0, d2, None),
        (22.432, 2.8, 1.49176),
        (-26.554, d4, None),
        (-8.504, 1.4, 1.49176),  # 5
        (10.584, d6, None),
        (13.635, 3.0, 1.49176),
        (-7.0, 0.0, None),
        (-7.0, 1.5, 1.58547),
        (-11.779, d10, None),  # 10
        (0.0, 0.2, 1.49176),
        (0.0, 19.8, None),
        (17.929, 2.0, 1.6668),
        (0.0, 0.8, None),
        (0.0, 0.4, 1.51633),  # 15
        (0.0, 0.0, None),
        (0.0, 0.4, 1.51633),
        (0.0, 4.4, None),
        (0.0, 34.14, 1.80518),
        (0.0, 3.15, None),  # 20
        (-600.204, 2.6, 1.49176),
        (-14.118, 2.0, None),
        (0.0, 1.2, 1.49176),
        (0.0, 12.0, None),
        (0.0, 0.0, None),  # 25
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
out["fe"] = focal_length(build(table[14:22], first=15))
out["fo_1"] = focal_length(build(table[0:14], first=1))
table = rows(*POSITIONS[3])
out["fo_3"] = focal_length(build(table[0:14], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
