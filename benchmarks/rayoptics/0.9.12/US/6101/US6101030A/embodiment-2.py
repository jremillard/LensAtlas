"""Zoom viewfinder with real image, 0.34 to 0.93 times. RayOptics 0.9.12.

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
    1: (7.87633, 5.13769, 1.20329),
    2: (1.98656, 5.61205, 6.61869),
    3: (1.01435, 0.82369, 12.37927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00039468, -1.8028e-05, 1.2971e-06, -3.121e-08),
    3: (0.0, -0.0010998, 3.921e-05, -6.8945e-06, 2.3443e-07),
    5: (0.0, -0.00043783, -1.3257e-05, -1.0073e-07, 7.4074e-08),
    12: (0.0, -0.00013099, 6.2753e-06, -3.1057e-07, 5.0633e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-35.193, 1.0, 1.58423),  # 1
        (6.9578, d2, None),
        (5.0366, 3.0, 1.49241),
        (8.5299, d4, None),
        (11.8781, 3.5075, 1.49241),  # 5
        (-9.7941, d6, None),
        (0.0, 13.75, 1.52542),
        (0.0, 1.9015, None),
        (0.0, 0.0, None),
        (11.4939, 29.5, 1.52542),  # 10
        (0.0, 1.8484, None),
        (13.1442, 2.1, 1.49241),
        (-54.1081, 16.5, None),
        (0.0, 0.0, None),  # 14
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
out["f_e"] = focal_length(build(table[9:13], first=10))
out["f_2"] = focal_length(build(table[2:4], first=3))
out["f_3"] = focal_length(build(table[4:6], first=5))
out["f_123W"] = focal_length(build(table[0:6], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
