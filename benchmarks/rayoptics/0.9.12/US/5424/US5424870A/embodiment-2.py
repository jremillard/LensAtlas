"""Zoom lens, 7 elements, 39.3 to 87.3 mm, f/4.2 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14
    1: (1.6, 11.017, 10.243234),
    2: (5.7, 6.536, 22.260833),
    3: (9.4, 2.8, 39.022107),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (7.2708, 4.1724e-05, -4.1979e-07, 2.5749e-09, 0.0, 0.0),
    3: (0.8719, 4.0494e-05, -7.0784e-07, -2.4891e-09, 0.0, 0.0),
    4: (0.0, -1.3628e-05, -1.2224e-07, -4.3104e-09, 0.0, 0.0),
    5: (2.0305, -2.07e-05, -3.8983e-07, 6.1214e-09, 2.1e-17, 0.0),
    8: (-2.0388, -2.5155e-05, 2.0881e-07, -2.1777e-09, -1.2116e-11, -4.9386e-13),
    9: (0.0, -3.6461e-06, -5.9309e-09, 2.0862e-11, 0.0, 0.0),
    11: (-1.030098, 2.8333e-05, 1.5343e-07, 3.5186e-09, -1.1493e-10, 5.3816e-13),
    12: (0.0, -1.6819e-05, 5.2979e-08, 4.2974e-10, -9.4257e-14, 0.0),
    13: (0.0, -3.2107e-06, -8.2841e-09, -1.0059e-10, 0.0, 0.0),
    14: (-14.709, -1.8504e-05, 2.5615e-07, -1.2897e-10, -1.87e-11, 6.5682e-14),
}  # fmt: skip


def rows(d4, d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-109.974, 2.5, 1.84666),  # 1
        (-504.727, 1.359, None),
        (19.409, 2.9, 1.5168),
        (-115.358, d4, None),
        (-28.745, 3.3, 1.80741),  # 5
        (1070.583, 4.8, None),
        (49.94, 2.801, 1.58267),
        (-15.93, d8, None),
        (-34.555, 1.2, 1.64769),
        (-32.721, 1.8, None),  # 10
        (-15.07, 0.9, 1.7725),
        (-48.445, 2.0, None),
        (-17.508, 1.0, 1.7545),
        (-32.27, d14, None),  # 14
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
