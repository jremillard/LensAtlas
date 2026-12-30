"""Miniature camera lens, 2 elements, 2.856 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it
DISTANCE = 1000.0  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-2.75211, -0.0312854, 0.70636, 0.0, -2.26249, 0.0, 11.225, 0.0, -25.4535, 0.0, 19.5012, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-20.8537, -0.00940036, 0.783522, 0.0, -1.67942, 0.0, 9.44396, 0.0, -22.61, 0.0, 5.03032, 0.0, 202.874, 0.0, -406.727, 0.0, 0.0, 0.0, 0.0),
    5: (-50.0, -0.0201914, -0.136749, 0.0, -1.28693, 0.0, 2.01103, 0.0, 8.36091, 0.0, -39.7735, 0.0, 32.4045, 0.0, 31.9637, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, 0.028071, 0.0, -0.203254, 0.0, 0.155952, 0.0, -0.0473225, 0.0, -0.00890531, 0.0, 0.00181231, 0.0, 0.00636243, 0.0, -0.00317275, 0.0, 0.000392206),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (0.0, -0.1232, None),
    (0.9181, 0.7015, 1.58313),
    (1.6817, 0.5159, None),
    (-8.4659, 1.2482, 1.58313),  # 5
    (0.0, 0.1645, None),
    (0.0, 0.21, 1.51633),
    (0.0, 0.354, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f_e1"] = focal_length(build(ROWS[2:4], first=3))
out["f_e2"] = focal_length(build(ROWS[4:6], first=5))
print(json.dumps(out))
