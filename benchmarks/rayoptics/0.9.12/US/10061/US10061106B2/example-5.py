"""US10061106B2/example-5: zoom lens, 17 elements, 12.24 to 78.38 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.24, 4.08, 0.6, 38.68, 2.5, 4.4),
    2: (30.98, 4.08, 19.78, 13.03, 10.48, 11.88),
    3: (78.38, 4.08, 52.91, 1.2, 20.35, 12.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.16835e-06, 1.31298e-07, -5.06743e-10, 7.69634e-13),
    7: (0.0, -2.1926e-05, 6.66708e-08, 7.53277e-10, -4.44491e-12),
    14: (0.0, -7.6524e-06, -1.02176e-08, 5.46368e-11, 0.0),
    15: (0.0, 1.33574e-05, -1.83553e-08, 7.53148e-11, 0.0),
    23: (0.0, 8.79672e-06, 5.90701e-10, 0.0, 0.0),
    27: (0.0, -2.95297e-07, 1.4618e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (138.864, 2.5, (1.85478, 24.8)),  # 1
        (93.63, 4.81, (1.497, 81.54)),
        (-3355.271, 0.15, None),
        (60.642, 4.43, (1.497, 81.54)),
        (174.982, d5, None),  # 5
        (547.663, 1.5, (1.88202, 37.22)),
        (16.167, 8.05, None),
        (-23.902, 1.0, (1.618, 63.4)),
        (36.492, 4.66, (2.00069, 25.46)),
        (-42.975, 2.79, None),  # 10
        (-19.012, 1.0, (1.883, 40.76)),
        (-30.591, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (26.075, 4.08, (1.58313, 59.38)),
        (-282.871, 4.0, None),  # 15
        (35.853, 3.75, (1.497, 81.54)),
        (-64.689, 0.5, None),
        (47.932, 1.0, (1.91082, 35.25)),
        (16.686, 2.29, (1.497, 81.54)),
        (24.749, 1.2, None),  # 20
        (23.568, 0.9, (1.85478, 24.8)),
        (16.012, 5.57, (1.58313, 59.38)),
        (-50.961, d23, None),
        (214.189, 0.9, (1.83481, 42.73)),
        (12.571, 2.64, (1.8081, 22.76)),  # 25
        (18.917, d26, None),
        (44.742, 7.78, (1.497, 81.54)),
        (-24.96, 1.3, (1.90366, 31.32)),
        (-29.434, 14.36, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 30
        (0.0, 0.8, None),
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
print(json.dumps(out))
