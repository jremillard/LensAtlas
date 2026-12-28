"""US8154806B2/embodiment-4: zoom lens, 11 elements, 6.2 to 52.05 mm, f/2.86 to 5.92. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d4, d8, d12, d20, d22, d26
    1: (6.2, 2.86, 0.7, 3.07, 18.38, 5.41, 5.55, 0.152799),
    2: (11.97, 4.24, 1.33, 3.28, 8.83, 16.37, 3.93, 0.151211),
    3: (52.05, 5.92, 19.76, 0.93, 1.11, 26.99, 3.39, 0.135729),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.52213, -6.9605e-07, 3.4969e-08, 1.55607e-10, -4.90068e-13),
    4: (10.9115, 9.6839e-06, 2.42334e-08, 8.44382e-10, -4.16289e-12),
    9: (-7.43571, 4.79997e-05, 1.60149e-06, -4.58529e-08, 9.26837e-10),
    14: (1.55204, -3.12111e-04, -1.39192e-06, -1.51094e-07, 3.1405e-09),
    21: (1.86927, -1.6021e-04, 1.19015e-05, -5.29046e-07, 1.00131e-08),
}  # fmt: skip


def rows(d4, d8, d12, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.249, 0.1, (1.62524, 25.2)),  # 1
        (19.56, 3.71, (1.8352, 53)),
        (131.938, 0.1, (1.59696, 29.4)),
        (62.39, d4, None),
        (47.005, 0.95, (1.816, 46.6)),  # 5
        (8.658, 4.0, None),
        (0.0, 11.5, (2.0033, 28.3)),
        (0.0, d8, None),
        (-25.03, 1.35, (1.56732, 42.8)),
        (12.972, 0.41, None),  # 10
        (16.074, 1.48, (1.92286, 18.9)),
        (60.477, d12, None),
        (0.0, 0.65, None),  # 13: stop
        (10.88, 2.09, (1.48749, 70.2)),
        (-28.952, 0.1, None),  # 15
        (6.168, 3.17, (1.48749, 70.2)),
        (11.459, 0.6, (2.0033, 28.3)),
        (5.134, 2.35, None),
        (10.468, 1.26, (1.48749, 70.2)),
        (51.682, d20, None),  # 20
        (31.729, 2.08, (1.48749, 70.2)),
        (-22.791, d22, None),
        (0.0, 0.6, (1.51633, 64.1)),
        (0.0, 0.9, None),
        (0.0, 0.4, (1.51633, 64.1)),  # 25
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
