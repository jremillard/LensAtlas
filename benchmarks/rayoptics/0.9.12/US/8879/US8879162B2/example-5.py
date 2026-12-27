"""US8879162B2/example-5: zoom lens, 6 elements, 5.01 to 19.25 mm, f/2.95 to 6.69. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (5.01, 2.95, 10.62, 2.37, 3.92),
    2: (9.57, 4.19, 4.32, 8.1, 3.34),
    3: (19.25, 6.69, 0.5, 18.46, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.28899e-03, -6.37925e-05, 1.51529e-06, -1.52648e-08),
    2: (-0.527, 9.7135e-04, 3.37846e-05, -2.05316e-06, 0.0),
    3: (0.0, -9.12718e-04, 0.0, 0.0, 0.0),
    4: (0.0, -9.95014e-04, -2.7605e-05, 1.4764e-06, -2.0923e-08),
    6: (0.37, -2.31889e-03, -8.42149e-06, -2.36917e-05, 0.0),
    7: (0.0, 4.36788e-04, 4.73162e-05, -2.08166e-05, 0.0),
    12: (0.0, 6.34942e-04, -1.39741e-05, 4.07374e-07, -4.92068e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-23.721, 0.2, (1.53071, 55.69)),  # 1
        (4.902, 1.45, None),
        (7.725, 1.6, (1.63493, 23.9)),
        (14.0, d4, None),
        (0.0, 0.74, None),  # 5: stop
        (4.387, 1.43, (1.58313, 59.46)),
        (-11.644, 0.1, None),
        (7.644, 1.21, (1.58313, 59.38)),
        (-15.93, 0.4, (1.64769, 33.79)),
        (3.154, d10, None),  # 10
        (-96.588, 1.78, (1.53071, 55.69)),
        (-8.442, d12, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.37, None),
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
