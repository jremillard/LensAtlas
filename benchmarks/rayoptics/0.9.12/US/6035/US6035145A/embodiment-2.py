"""Zoom viewfinder, angular magnification 0.4 to 1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (1.74, 10.95, 0.96),
    2: (5.98, 1.4, 6.26),
}

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.00018485, -5.8473e-07),
    3: (-2.0, 0.0010167, -2.2945e-05),
    6: (0.0, 0.0008942, -1.8793e-06),
    14: (0.0, 3.1153e-05, 2.1175e-07),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (14.264, 2.99, 1.49176),  # 1
        (-17.752, d2, None),
        (-5.546, 1.2, 1.58547),
        (8.123, d4, None),
        (9.172, 2.6, 1.49176),  # 5
        (-7.991, d6, None),
        (-24.027, 26.42, 1.49176),
        (0.0, 0.5, None),
        (12.309, 2.2, 1.49176),
        (0.0, 4.0, None),  # 10
        (0.0, 31.0, 1.49176),
        (0.0, 2.0, None),
        (25.758, 2.5, 1.49176),
        (-29.461, 0.0, None),  # 14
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
out["fe"] = focal_length(build(table[10:14], first=11))
out["fo_1"] = focal_length(build(table[0:9], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:9], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
