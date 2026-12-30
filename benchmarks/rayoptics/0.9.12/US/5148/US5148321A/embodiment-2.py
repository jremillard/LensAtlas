"""Zoom lens, 8 elements, 35 to 70 mm, f/4.5 to 7.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d15
    1: (4.029, 10.478, 9.808223),
    2: (8.779, 5.728, 21.13468),
    3: (12.374, 2.133, 35.81726),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 0.00013581, 5.9395e-06, -4.9882e-07, 1.7117e-08),
    13: (0.0, 6.5586e-05, 8.7679e-07, -6.5144e-09, 3.731e-11),
}  # fmt: skip


def rows(d3, d12, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (14.2166, 1.05, 1.78472),  # 1
        (10.5466, 2.6711, 1.72),
        (19.4623, d3, None),
        (0.0, 1.32, None),
        (-13.8694, 0.8, 1.834),  # 5
        (-36.1091, 0.1, None),
        (11.1824, 1.3767, 1.7432),
        (11.1428, 0.7143, None),
        (40.7934, 1.8992, 1.56384),
        (-19.5472, 1.5738, None),  # 10
        (-27.8, 1.83, 1.57501),
        (-12.4168, d12, None),
        (-13.0391, 0.1, 1.52492),
        (-17.401, 1.5796, 1.51633),
        (181.288, d15, None),  # 15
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
