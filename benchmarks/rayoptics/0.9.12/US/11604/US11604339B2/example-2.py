"""US11604339B2/example-2: zoom lens, 33 elements, 8.266 to 997.096 mm, f/1.76 to 5.17. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36

POSITIONS = {  # focal length, F-number, d12, d23, d28, d35
    1: (8.266, 1.76, 2.617, 295.48, 2.496, 2.318),
    2: (430.006, 2.23, 173.211, 41.801, 12.215, 75.684),
    3: (997.096, 5.17, 179.288, 2.938, 4.223, 116.461),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (0.0, 3.3484999e-07, 3.4708539e-07, 1.781564e-07, -4.5054058e-08, 6.7040497e-09, -5.9737791e-10, 3.4501013e-11, -1.7034215e-12, 9.6957627e-14, -4.4624137e-15, 8.3632689e-17, 2.0291266e-18, -1.181314e-19, 1.5090915e-21),
    25: (0.0, 1.4341034e-09, 1.0726671e-07, -5.45983e-09, 4.5446725e-10, -1.180822e-11, 7.9933403e-14, -9.1511307e-15, 3.7107919e-16, 5.5308506e-18, -2.9574739e-19, -2.3635232e-21, 1.2147121e-22, 3.7765063e-25, -1.9548099e-26),
    31: (0.0, -2.4837372e-09, -2.3796633e-07, -1.1625905e-08, 1.0618218e-09, -3.9021456e-11, 3.657903e-13, 2.2388337e-15, 2.8939265e-16, -5.6245445e-18, -1.6931128e-19, 2.243072e-21, 5.3204136e-23, -3.501078e-25, -6.9906878e-27),
}  # fmt: skip


def rows(d12, d23, d28, d35):
    """Surfaces 1 to 64: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1187.78403, 4.4, (1.83501, 43.13)),  # 1
        (375.54481, 2.0, None),
        (380.21694, 24.1, (1.43387, 95.18)),
        (-618.17093, 0.12, None),
        (587.88779, 13.348, (1.43387, 95.18)),  # 5
        (-1479.78944, 21.298, None),
        (397.82458, 17.474, (1.43387, 95.18)),
        (-2309.01385, 0.12, None),
        (295.70296, 19.065, (1.437, 95.1)),
        (197056.58783, 2.899, None),  # 10
        (172.59872, 16.214, (1.437, 95.1)),
        (363.1035, d12, None),
        (935.98696, 1.8, (1.90366, 31.31)),
        (50.73223, 6.01, None),
        (-135.10191, 1.8, (1.8707, 40.73)),  # 15
        (40.808, 4.96, (1.437, 95.1)),
        (150.59356, 4.69, None),
        (-53.0433, 1.8, (1.898, 34)),
        (136.794, 4.72, (1.89286, 20.36)),
        (-96.87418, 0.14, None),  # 20
        (440.21414, 9.39, (1.80518, 25.45)),
        (-34.56, 1.82, (1.804, 46.53)),
        (-572.90804, d23, None),
        (246.87583, 11.64, (1.497, 81.54)),
        (-123.60927, 0.12, None),  # 25
        (416.68258, 10.11, (1.437, 95.1)),
        (-127.844, 2.52, (1.5927, 35.27)),
        (-1862.36878, d28, None),
        (120.01989, 12.81, (1.437, 95.1)),
        (-225.91503, 0.12, None),  # 30
        (239.27475, 6.17, (1.437, 95.1)),
        (-432.65553, 0.23, None),
        (884.55488, 2.41, (1.85883, 30)),
        (162.556, 9.05, (1.437, 95.1)),
        (-316.4619, d35, None),  # 35
        (0.0, 5.74, None),  # 36: stop
        (-109.60235, 1.3, (1.801, 34.97)),
        (82.2928, 0.12, None),
        (49.51289, 4.61, (1.84666, 23.78)),
        (354.30763, 0.86, None),  # 40
        (-531.15341, 1.3, (1.64, 60.08)),
        (82.11128, 9.77, None),
        (-446.16003, 2.45, (1.801, 34.97)),
        (49.371, 16.95, (1.80518, 25.43)),
        (-59.80055, 1.65, None),  # 45
        (-37.24, 1.8, (1.7725, 49.6)),
        (37.24, 8.7, (1.53172, 48.84)),
        (-74.93557, 0.12, None),
        (-195.94504, 3.16, (1.56732, 42.82)),
        (-78.4384, 8.51, None),  # 50
        (-59.29837, 4.28, (1.54814, 45.78)),
        (-33.89154, 0.58, None),
        (-925.12829, 9.19, (2.00069, 25.46)),
        (53.62076, 1.22, None),
        (40.81294, 11.26, (1.53172, 48.84)),  # 55
        (-40.81294, 0.12, None),
        (78.01863, 7.68, (1.59551, 39.24)),
        (-30.209, 2.1, (2.00069, 25.46)),
        (-150.40026, 0.25, None),
        (0.0, 1.0, (1.51633, 64.14)),  # 60
        (0.0, 11.372, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.51, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 59, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[58:-1])
    )
print(json.dumps(out))
