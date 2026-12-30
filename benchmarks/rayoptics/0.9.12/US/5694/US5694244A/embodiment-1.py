"""Zoom viewfinder, angular magnification 0.44 to 1.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (1.52, 14.98, 1.5),
    2: (6.95, 2.39, 8.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001483, -3.49e-07, 0.0),
    5: (0.0, 0.000477, 2.14e-06, 0.0),
    6: (0.0, -0.0002167, 3.2e-06, 0.0),
    8: (0.0, 0.0002525, 8.42e-07, 0.0),
    17: (0.0, -3.46e-05, -9.98e-07, 1.107e-08),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.55, 1.49176),  # 1
        (0.0, 1.49, None),
        (43.3, 2.5, 1.49176),
        (-14.39, d4, None),
        (-8.5, 1.4, 1.58547),  # 5
        (13.11, d6, None),
        (13.9, 2.7, 1.49176),
        (-12.611, d8, None),
        (0.0, 0.2, 1.49176),
        (0.0, 19.94, None),  # 10
        (20.049, 2.0, 1.6668),
        (-379.03, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 4.4, None),
        (0.0, 34.14, 1.80518),  # 15
        (0.0, 3.15, None),
        (18.113, 2.6, 1.49176),
        (-54.3, 2.0, None),
        (0.0, 1.2, 1.49176),
        (0.0, 12.0, None),  # 20
        (0.0, 0.0, None),  # 21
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
out["fe"] = focal_length(build(table[12:18], first=13))
out["fo_1"] = focal_length(build(table[0:12], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
