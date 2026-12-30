"""Zoom lens, 6 elements, 6.62 to 18.9 mm, f/2.85 to 5.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (15.57, 9.36, 1.2, 0.508019),
    2: (6.68, 12.22, 2.49, 0.52209),
    3: (1.64, 15.13, 6.5, 0.538104),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000421565, -3.66521e-05, 1.77718e-06, -4.17073e-08, 3.60991e-10),
    2: (0.0, -0.000136193, -3.26318e-05, -1.51487e-06, 1.60795e-07, -5.28946e-09),
    5: (0.0, -0.000376131, 1.04338e-06, -1.32451e-06, 1.15003e-07, 0.0),
    6: (0.0, 0.000793462, -2.04533e-05, 1.23822e-06, 2.56047e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (75.263, 0.72, 1.85049),  # 1
        (5.304, 2.89, None),
        (11.037, 1.33, 1.92286),
        (22.921, d4, None),
        (6.056, 1.97, 1.58313),  # 5
        (-14.562, 1.51, None),
        (-40.942, 0.65, 2.0816),
        (7.514, 1.11, None),
        (17.17, 1.47, 1.5168),
        (-6.359, d10, None),  # 10
        (-6.831, 1.2, 1.713),
        (-8.857, d12, None),
        (0.0, 0.64, 1.54892),
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
