"""Projection lens, 13 elements, 7.42 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 6.01e-06, -3.09e-09, 9.66e-13, 3.41e-17, -4.61e-20, -2.72e-23, 1.11e-26),
    2: (0.0, 3.8e-06, -2.49e-09, 2.6e-14, -3.53e-16, 3.39e-19, -4.05e-23, -1.12e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (249.568, 5.0, 1.525),  # 1
    (52.506, 4.91, None),
    (60.66, 4.0, 1.62),
    (31.395, 13.14, None),
    (58.75, 3.5, 1.589),  # 5
    (23.883, 19.08, None),
    (68.864, 3.0, 1.589),
    (18.876, 9.81, None),
    (-28.726, 2.2, 1.497),
    (55.919, 2.33, None),  # 10
    (-1471.65, 5.32, 1.762),
    (-43.622, 1.23, None),
    (33.492, 9.11, 1.569),
    (-64.372, 22.67, None),
    (0.0, 0.42, None),  # 15
    (40.486, 3.55, 1.569),
    (-14.063, 1.2, 1.883),
    (15.197, 9.0, 1.569),
    (-39.378, 0.36, None),
    (124.773, 1.2, 1.804),  # 20
    (24.776, 3.15, 1.497),
    (-47.457, 0.1, None),
    (51.78, 3.68, 1.497),
    (-20.293, 29.8275, None),
    (0.0, 1.05, 1.507),  # 25
    (0.0, 1.14594, None),  # 26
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_1_10"] = focal_length(build(ROWS[0:10], first=1))
out["f_16_24"] = focal_length(build(ROWS[15:24], first=16))
print(json.dumps(out))
