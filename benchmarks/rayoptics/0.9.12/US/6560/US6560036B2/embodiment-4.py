"""Zoom viewfinder, angular magnification 0.4 to 1.54. RayOptics 0.9.12.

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
    1: (0.7908, 2.2947, 9.3593),
    2: (5.0016, 1.179, 6.2643),
    3: (6.3473, 5.0483, 1.0492),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-7.5632, -1.6283e-05, 6.5852e-07, -3.8706e-08, 1.0413e-09),
    4: (-1.2812, -0.0008756, -1.0971e-05, 2.0548e-06, -8.6194e-08),
    7: (-2.3737, 0.00012104, -2.6389e-05, 2.0345e-06, -1.2819e-08),
    8: (-0.2486, 0.00050207, -4.4132e-06, -4.8835e-07, 6.7496e-08),
    15: (-8.6172, -4.7758e-05, 3.15e-06, -1.6131e-07, 3.4949e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (17.5506, 2.5564, 1.49241),  # 1
        (-14.8659, d2, None),
        (-16.5413, 0.9, 1.58423),
        (20.8906, d4, None),
        (-7.5695, 0.8, 1.58423),  # 5
        (17.8335, d6, None),
        (8.47, 3.5, 1.49241),
        (-8.045, 1.5988, None),
        (0.0, 15.8, 1.52542),
        (0.0, 3.0655, None),  # 10
        (0.0, 2.1, None),
        (29.8896, 27.4991, 1.52542),
        (0.0, 0.6991, None),
        (19.8152, 2.3505, 1.49241),
        (-22.7187, 16.5, None),  # 15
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
out["fe"] = focal_length(build(table[8:15], first=9))
out["f1"] = focal_length(build(table[0:2], first=1))
out["f2"] = focal_length(build(table[2:4], first=3))
out["f3"] = focal_length(build(table[4:6], first=5))
out["f4"] = focal_length(build(table[6:8], first=7))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
