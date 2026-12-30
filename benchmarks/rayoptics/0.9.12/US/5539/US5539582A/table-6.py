"""Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (17.819, 14.297, 13.048099),
    2: (11.719, 7.32, 36.653576),
    3: (2.3, 4.6, 66.323697),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -9.7191e-06, 7.1675e-07, -2.8744e-08, 5.7159e-10, -4.1336e-12),
    7: (0.0, 5.1121e-05, 5.9017e-07, -2.651e-08, 6.6516e-10, -5.8622e-12),
    12: (0.0, 3.8379e-05, -3.4412e-07, 1.2398e-08, -1.5708e-10, 8.3494e-13),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (122.843, 1.1, 1.72),  # 1
        (16.636, 1.85, None),
        (18.328, 4.0, 1.70055),
        (42.144, d4, None),
        (0.0, 0.6, None),  # 5
        (14.075, 4.5, 1.60311),
        (-2575.2561, 0.5, None),
        (-79.004, 4.0, 1.84666),
        (18.259, 1.3, None),
        (33.82, 3.65, 1.66446),  # 10
        (-19.939, d11, None),
        (-61.107, 3.75, 1.5834),
        (-17.994, 2.6, None),
        (-12.421, 1.0, 1.7725),
        (-175.424, d15, None),  # 15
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
