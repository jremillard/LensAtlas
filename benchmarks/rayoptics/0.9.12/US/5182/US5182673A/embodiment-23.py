"""Zoom lens, 9 elements, 35.998 to 101.987 mm, f/2.63 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (26.796, 7.065382),
    2: (10.485, 16.78205),
    3: (0.8, 33.12713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.806579, -1.11456e-05, -5.08768e-08, -1.06122e-10, 1.80469e-13),
    16: (-0.551248, -7.16839e-06, 7.92465e-09, -3.13423e-10, 4.44033e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-75.61, 1.0, 1.835),  # 1
        (36.909, 1.755, None),
        (40.442, 4.041, 1.84666),
        (183.707, d4, None),
        (20.506, 7.045, 1.56138),  # 5
        (-250.205, 0.8, None),
        (24.543, 3.773, 1.5168),
        (-116.994, 0.551, None),
        (-58.118, 1.0, 1.8503),
        (18.648, 8.695, 1.497),  # 10
        (-33.248, 1.0, None),
        (0.0, 12.713, None),
        (-56.396, 6.86, 1.7847),
        (-11.814, 1.0, 1.883),
        (-51.477, 4.97, None),  # 15
        (-12.778, 1.0, 1.62041),
        (-39.766, d17, None),  # 17
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
