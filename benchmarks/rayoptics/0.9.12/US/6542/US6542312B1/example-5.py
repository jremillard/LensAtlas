"""Zoom lens, 10 elements, 3.647 to 51.317 mm, f/1.856 to 2.996. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.6, 14.98, 7.99, 1.01, 3.975385),
    2: (11.258, 4.322, 1.958, 7.042, 3.977391),
    3: (13.722, 1.858, 6.114, 2.886, 3.975743),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-1.4604, -0.000308974, 1.31629e-06),
    16: (-0.257376, -9.44773e-05, 2.49141e-06),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (35.088, 0.7, 1.80518),  # 1
        (15.861, 4.2, 1.60311),
        (-169.488, 0.15, None),
        (14.758, 2.45, 1.6968),
        (46.48, d5, None),  # 5
        (48.342, 0.5, 1.806),
        (3.931, 2.02, None),
        (-6.559, 0.55, 1.66547),
        (4.179, 1.9, 1.80518),
        (-450.0, d10, None),  # 10
        (9.022, 2.8, 1.5145),
        (-11.574, 2.09, None),
        (-14.5, 0.8, 1.7552),
        (9.153, 3.3, 1.53358),
        (-9.134, d15, None),  # 15
        (9.8, 1.8, 1.5145),
        (211.668, d17, None),
        (0.0, 2.6, 1.51633),
        (0.0, d19, None),  # 19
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group3"] = focal_length(build(table[10:15], first=11))
out["f_group4"] = focal_length(build(table[15:17], first=16))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
