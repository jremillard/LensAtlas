"""Zoom lens, 8 elements, 6.61 to 31.74 mm, f/3.6 to 6.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d13, d15
    1: (1.26, 12.51, 4.42, 2.69),
    2: (7.82, 5.36, 6.52, 4.42),
    3: (13.73, 1.54, 14.1, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.089, 0.000804207, -2.03534e-05, 2.82387e-07, -1.69194e-09),
    5: (-0.329, 0.000428184, 2.10097e-05, -1.65174e-06, 1.28854e-08),
    9: (-0.166, -0.000203573, 4.18417e-05, 3.69979e-06, 0.0),
    10: (0.0, 0.000935195, 6.75272e-05, 5.3041e-06, 3.12395e-08),
    14: (-1.49, 5.63156e-05, 1.24846e-05, -1.047e-06, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (22.824, 0.8, 1.84666),  # 1
        (14.601, 2.82, 1.72916),
        (414.79, d3, None),
        (-19.623, 0.9, 1.80495),
        (5.406, 1.71, None),  # 5
        (8.975, 2.07, 1.92286),
        (20.246, d7, None),
        (0.0, 0.1, None),
        (5.364, 2.57, 1.58313),
        (-16.396, 0.1, None),  # 10
        (8.877, 2.16, 1.72916),
        (-5.099, 0.4, 1.801),
        (4.24, d13, None),
        (11.188, 2.14, 1.52542),
        (-171.452, d15, None),  # 15
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 19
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
