"""Zoom viewfinder, angular magnification 0.4 to 1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (0.7237, 2.9842, 8.7131),
    2: (4.518, 1.7016, 6.2015),
    3: (6.6291, 4.7725, 1.0193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-5.1981, 0.00011712, 1.508e-07, -6.9821e-08, 1.2409e-09),
    4: (-1.0357, -0.0021676, 7.9331e-05, -4.3248e-06, -4.2958e-08),
    5: (-0.1064, -0.00081432, -6.6535e-05, 4.9274e-06, -2.1903e-07),
    7: (-1.4125, -2.0404e-05, -1.5401e-05, 1.2201e-06, 3.3333e-09),
    8: (-0.9964, 0.0004592, -2.3832e-05, 1.3183e-06, 1.9887e-09),
    14: (4.7904, -0.00035083, -3.911e-06, 3.533e-08, -1.0187e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (14.7217, 3.1342, 1.49235),  # 1
        (-15.5867, d2, None),
        (-14.2884, 0.8, 1.58423),
        (9.3945, d4, None),
        (-5.8792, 0.72, 1.49235),  # 5
        (0.0, d6, None),
        (8.9005, 3.1, 1.49235),
        (-8.0221, 0.3, None),
        (0.0, 19.8133, 1.52542),
        (0.0, 3.0655, None),  # 10
        (0.0, 0.0, None),
        (20.1127, 29.35, 1.52542),
        (0.0, 1.2, None),
        (13.5416, 2.1105, 1.49235),
        (-44.0049, 16.5, None),  # 15
        (0.0, 0.0, None),  # 16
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
out["f4"] = focal_length(build(table[6:8], first=7))
out["fe"] = focal_length(build(table[8:15], first=9))
out["f1"] = focal_length(build(table[0:2], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
