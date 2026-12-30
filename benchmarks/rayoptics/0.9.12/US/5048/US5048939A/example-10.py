"""Zoom lens, 11 elements, 8.9 to 49 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (0.63, 15.54, 5.41, 3.13, 9.87, 6.430042),
    2: (15.56, 1.58, 4.45, 2.89, 10.11, 6.431351),
    3: (18.19, 2.4, 1.0, 2.56, 10.44, 6.423511),
    4: (0.63, 15.54, 5.41, 3.11, 9.89, 6.430584),
    5: (15.56, 1.58, 4.45, 2.63, 10.37, 6.441989),
    6: (18.19, 2.4, 1.0, 1.99, 11.01, 6.458767),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-8.7423, -3.5619e-05, -1.7166e-07, -3.9764e-09, -6.528e-12),
    21: (-0.205, 1.3388e-05, -5.133e-07, -1.4074e-09, -5.3122e-11),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (56.46, 0.9, 1.8467),  # 1
        (30.6, 5.45, 1.5891),
        (-98.72, 0.2, None),
        (24.65, 3.2, 1.5891),
        (56.35, d5, None),  # 5
        (25.83, 0.85, 1.7432),
        (10.42, 3.55, None),
        (-15.56, 0.85, 1.7432),
        (11.6, 2.45, 1.8467),
        (365.5, d10, None),  # 10
        (-16.61, 0.85, 1.7352),
        (-79.36, d12, None),
        (22.66, 2.92, 1.5891),
        (-30.41, 0.8, None),
        (0.0, d15, None),  # 15
        (19.58, 3.52, 1.713),
        (-72.97, 0.2, None),
        (78.7, 0.85, 1.8052),
        (11.69, 1.41, None),
        (23.06, 4.0, 1.5891),  # 20
        (-16.86, d21, None),
        (0.0, 2.76, 1.5231),
        (0.0, d23, None),  # 23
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
