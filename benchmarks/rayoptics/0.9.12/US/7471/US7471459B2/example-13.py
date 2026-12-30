"""Zoom lens, 6 elements, 7.793 to 22.406 mm, f/2.85 to 4.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (15.6, 3.96, 6.15),
    2: (6.42, 4.68, 9.71),
    3: (1.0, 7.13, 15.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.481, 5.33432e-05, 1.31789e-06, -1.87256e-08, -4.79094e-11),
    6: (-0.117, -9.8724e-05, -5.15054e-06, 1.80533e-07, -2.13356e-08),
    9: (-0.377, 0.001634, 3.9767e-05, 2.09267e-06, 1.70358e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-120.395, 1.0, 1.8061),  # 1
        (7.653, 1.6, None),
        (10.272, 1.6, 1.92286),
        (19.021, d4, None),
        (0.0, -0.6, None),  # 5
        (6.092, 2.7, 1.8061),
        (-8.957, 0.5, 1.6727),
        (3.826, 2.0, 1.497),
        (9.512, d9, None),
        (14.529, 1.6, 1.51633),  # 10
        (507.947, d11, None),
        (0.0, 0.6, 1.51633),
        (0.0, 0.6, None),
        (0.0, 0.6, 1.51633),
        (0.0, 0.53, None),  # 15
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
