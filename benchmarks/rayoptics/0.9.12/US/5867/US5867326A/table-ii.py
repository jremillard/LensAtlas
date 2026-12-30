"""Zoom projection lens for a liquid crystal projector, 9 elements, focal length 0.986 to 1.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 0.049  # no value depends on it

POSITIONS = {  # d6, d8, d16, d20
    1: (0.475, 0.0966, 1.996, -2.13923e-05),
    2: (0.243, 0.156, 2.337, -0.0005370259),
    3: (0.056, 0.207, 2.777, -0.003843744),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.5474, 0.1967, 1.5, 0.8929),
}  # fmt: skip


def rows(d6, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (1.525, 0.065, 1.49018),  # 1
        (0.46, 0.476, None),
        (-0.544, 0.034, 1.5168),
        (1.399, 0.0001, None),
        (1.326, 0.088, 1.70154),  # 5
        (-1.326, d6, None),
        (1.606, 0.072, 1.65844),
        (-2.544, d8, None),
        (-0.991, 0.034, 1.51742),
        (-1.718, 0.382, None),  # 10
        (-3.361, 0.037, 1.84666),
        (2.029, 0.022, None),
        (9.748, 0.083, 1.62041),
        (-1.063, 0.002, None),
        (1.963, 0.07, 1.62299),  # 15
        (-3.454, d16, None),
        (1.367, 0.132, 1.51633),
        (0.0, 0.113, None),
        (0.0, 0.023, 1.51633),
        (0.0, d20, None),  # 20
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
out["f_group1"] = focal_length(build(table[0:6], first=1))
out["f_group2"] = focal_length(build(table[6:8], first=7))
out["f_group3"] = focal_length(build(table[8:16], first=9))
out["f_group4"] = focal_length(build(table[16:18], first=17))
print(json.dumps(out))
