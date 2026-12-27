"""US7307797B2/embodiment-9: zoom lens, 11 elements, 5.28 to 50.72 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d26; F/4 is assumed, no result depends on it
    1: (5.28, 4.0, 0.7, 16.594, 5.2331, 5.1335, 0.872302),
    2: (17.23, 4.0, 9.9286, 6.2602, 8.0229, 12.6767, 0.846773),
    3: (50.72, 4.0, 17.4428, 0.9, 18.9485, 7.1127, 0.906811),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.5604e-04, 4.9503e-07, 1.6624e-08, 4.0776e-09),
    18: (0.0, -4.6806e-04, -3.3313e-07, -1.5165e-06, 8.4085e-08),
    21: (0.14744, -6.3685e-05, 1.5223e-06, -1.3252e-07, 3.0861e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.456, 0.9, (1.84666, 23.78)),  # 1
        (21.617, 3.7, (1.48749, 70.45)),
        (0.0, 0.15, None),
        (24.369, 2.7, (1.7725, 49.65)),
        (109.332, d5, None),  # 5
        (109.332, 0.63, (1.83481, 42.72)),
        (6.1, 3.5086, None),
        (0.0, 4.4, (1.7725, 49.65)),
        (0.0, 4.4, (1.7725, 49.65)),
        (0.0, 0.3059, None),  # 10
        (-21.324, 0.72, (1.60602, 57.44)),
        (13.194, 0.3108, None),
        (22.481, 1.5, (1.84666, 23.78)),
        (-39.659, d14, None),  # 14: stop
        (0.0, 0.9, None),  # 15
        (8.029, 1.94, (1.8061, 40.73)),
        (115.379, 1.8863, None),
        (10.921, 2.0, (1.66547, 55.18)),
        (-9.554, 0.58, (1.80518, 25.46)),
        (6.051, d20, None),  # 20
        (11.538, 1.6, (1.51835, 70.33)),
        (39.674, d22, None),
        (10.884, 2.0, (1.48749, 70.45)),
        (-34.597, 2.2424, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
