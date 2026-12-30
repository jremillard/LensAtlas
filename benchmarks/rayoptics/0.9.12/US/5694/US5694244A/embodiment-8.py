"""Zoom viewfinder, angular magnification 0.43 to 1.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8, d12
    1: (1.9, 1.5, 15.05, 1.6),
    2: (1.5, 7.44, 2.4, 8.71),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.000113, -2.02e-07, 0.0),
    7: (0.0, 0.000612, 5.48e-06, 0.0),
    8: (0.0, -0.000285, 4.43e-06, 0.0),
    12: (0.0, 0.000184, 9.05e-07, 0.0),
    23: (0.0, -3.77e-05, -2.32e-07, 1.55e-09),
}  # fmt: skip


def rows(d2, d6, d8, d12):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.55, 1.49176),  # 1
        (0.0, d2, None),
        (31.25, 1.5, 1.58547),
        (12.0, 0.0, None),
        (12.0, 3.5, 1.49176),  # 5
        (-15.685, d6, None),
        (-7.45, 1.4, 1.49176),
        (11.256, d8, None),
        (15.668, 2.3, 1.49176),
        (-9.8, 0.0, None),  # 10
        (-9.8, 1.5, 1.58547),
        (-11.191, d12, None),
        (0.0, 0.2, 1.49176),
        (0.0, 19.8, None),
        (19.634, 2.0, 1.6668),  # 15
        (0.0, 0.8, None),
        (0.0, 0.4, 1.51633),
        (0.0, 0.0, None),
        (0.0, 0.4, 1.51633),
        (0.0, 4.4, None),  # 20
        (0.0, 34.14, 1.80518),
        (0.0, 3.15, None),
        (37.614, 2.6, 1.49176),
        (-22.017, 2.0, None),
        (0.0, 1.2, 1.49176),  # 25
        (0.0, 12.73, None),
        (0.0, 0.0, None),  # 27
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
out["fe"] = focal_length(build(table[16:24], first=17))
out["fo_1"] = focal_length(build(table[0:16], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:16], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["dioptre"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
