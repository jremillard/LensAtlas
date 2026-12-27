"""US10656398B2/example-2: zoom lens, 17 elements, 12.238 to 97.981 mm, f/4.08 to 4.07. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d24, d27
    1: (12.238, 4.075, 0.6, 17.691, 21.0, 2.5, 4.263),
    2: (34.627, 4.075, 14.011, 6.972, 5.014, 13.3, 12.406),
    3: (97.981, 4.073, 44.11, 1.0, 1.506, 19.586, 14.689),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.9753e-05, -2.468e-07, 3.005e-10, 0.0),
    9: (0.0, -3.5396e-05, -2.9197e-07, 0.0, 0.0),
    12: (0.0, 1.3572e-05, 5.825e-08, 0.0, 0.0),
    13: (0.0, -1.2282e-05, 0.0, 0.0, 0.0),
    15: (0.0, -8.8594e-06, -8.6927e-09, -4.782e-11, -1.0166e-14),
    16: (0.0, 1.3582e-05, -1.462e-08, 0.0, 0.0),
    24: (0.0, 1.7867e-05, 1.1887e-08, -4.8566e-11, 0.0),
    28: (0.0, 2.4885e-06, 2.0316e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d24, d27):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.868, 2.25, (1.85478, 24.8)),  # 1
        (60.902, 6.0, (1.497, 81.54)),
        (-1493.46, 0.15, None),
        (48.944, 4.602, (1.497, 81.54)),
        (134.439, d5, None),  # 5
        (174.592, 1.5, (1.883, 40.76)),
        (12.382, 5.95, None),
        (-61.925, 1.6, (1.497, 81.54)),
        (34.608, 1.091, None),
        (6000.0, 5.664, (1.85478, 24.8)),  # 10
        (-20.382, 0.997, None),
        (-15.46, 1.2, (1.8061, 40.92)),
        (-33.768, d13, None),
        (0.0, d14, None),  # 14: stop
        (21.437, 4.468, (1.58313, 59.38)),  # 15
        (-302.665, 3.401, None),
        (35.824, 3.367, (1.497, 81.54)),
        (-89.832, 0.2, None),
        (55.128, 1.0, (1.91082, 35.25)),
        (13.177, 3.413, (1.53996, 59.46)),  # 20
        (26.168, 1.2, None),
        (22.428, 1.15, (1.74077, 27.79)),
        (18.137, 6.467, (1.497, 81.54)),
        (-40.53, d24, None),
        (-409.537, 0.9, (1.8061, 40.92)),  # 25
        (13.247, 2.996, (1.8081, 22.76)),
        (25.765, d27, None),
        (49.615, 9.34, (1.59201, 67.02)),
        (-17.859, 1.3, (1.90366, 31.32)),
        (-32.538, 15.322, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
