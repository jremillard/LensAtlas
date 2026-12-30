"""Zoom lens, 13 elements, 7.52 to 60 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 14
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d13, d18, d23, d27
    1: (1.5, 39.842, 3.039, 0.1, 4.500224),
    2: (22.83, 18.512, 1.601, 1.535, 4.505609),
    3: (39.341, 2.0, 1.713, 1.423, 4.506988),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -4.541e-05, 1.0984e-08, -1.5415e-09),
    16: (-1.0, -1.7051e-05, -3.3448e-11, -2.1172e-09),
    24: (0.0, -4.4752e-08, -1.427e-08, -3.9118e-09),
}  # fmt: skip


def rows(d5, d13, d18, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (137.6711, 1.8, 1.84281),  # 1
        (66.4571, 5.6, 1.57098),
        (-271.6983, 0.1, None),
        (48.4907, 4.0, 1.75844),
        (131.0602, d5, None),  # 5
        (126.7542, 1.0, 1.62032),
        (15.7517, 6.9076, None),
        (-49.1898, 1.0, 1.57098),
        (49.7962, 0.2, None),
        (25.1187, 2.0, 1.85504),  # 10
        (92.7708, 2.9512, None),
        (-31.6994, 2.0, 1.62032),
        (85.3332, d13, None),
        (0.0, 1.1, None),
        (22.2995, 4.1553, 1.57098),  # 15
        (-20.1628, 1.0629, None),
        (-15.8936, 1.0, 1.82017),
        (-79.7583, d18, None),
        (62.6218, 3.7459, 1.82017),
        (-31.3011, 0.1, None),  # 20
        (18.4299, 1.0, 1.81264),
        (10.3448, 4.9146, 1.62032),
        (-169.8183, d23, None),
        (9.5808, 1.4502, 1.69417),
        (6.0393, 5.3543, None),  # 25
        (0.0, 5.0, 1.51825),
        (0.0, d27, None),  # 27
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
