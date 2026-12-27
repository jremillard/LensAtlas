"""US8922699B2/embodiment-2: zoom lens, 16 elements, 24.74 to 157.66 mm, f/4.06 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d22, d25
    1: (24.74, 4.06, 1.2, 27.64, 0.997, 13.481),
    2: (62.45, 5.06, 15.636, 13.204, 6.047, 8.431),
    3: (157.66, 5.77, 26.34, 2.5, 4.213, 10.265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.83901e-06, -2.36246e-09, -2.48384e-10, 1.27101e-12),
    7: (0.0, 1.13294e-05, 8.0931e-08, 0.0, 0.0),
    15: (-1.8468, 2.12827e-05, 8.60266e-08, 3.16062e-10, 9.36198e-13),
    16: (0.0, 2.16975e-05, 1.08126e-07, 0.0, 0.0),
    17: (0.0, -1.20606e-05, 5.04612e-08, -9.72351e-10, 3.87902e-12),
    25: (0.0, -1.33198e-05, -3.94224e-08, 7.38435e-11, -2.65679e-12),
}  # fmt: skip


def rows(d5, d13, d22, d25):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.5477, 1.4, (1.92068, 24.3)),  # 1
        (39.5533, 7.821, (1.497, 81.6)),
        (-317.2744, 0.3, None),
        (36.2958, 4.7, (1.618, 63.4)),
        (142.8279, d5, None),  # 5
        (69.5339, 1.1, (1.88202, 37.2)),
        (14.0945, 4.438, None),
        (-36.1035, 0.8, (2.001, 29.1)),
        (73.9817, 0.5, None),
        (28.9431, 2.531, (2.10655, 17.1)),  # 10
        (-71.2168, 0.852, None),
        (-24.642, 0.8, (1.83481, 42.7)),
        (102.1813, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (18.1819, 3.639, (1.55332, 71.7)),  # 15
        (-103.4874, 2.5, None),
        (34.1068, 4.249, (1.62263, 58.2)),
        (-22.6219, 0.8, (1.84666, 23.8)),
        (-45.2438, 0.5, None),
        (44.6734, 0.8, (2.001, 29.1)),  # 20
        (11.3651, 3.59, (1.62004, 36.3)),
        (-62.8607, d22, None),
        (115.0018, 2.954, (1.84666, 23.8)),
        (-14.748, 0.8, (1.88202, 37.2)),
        (18.432, d25, None),  # 25
        (61.634, 3.84, (1.51742, 52.2)),
        (-25.5238, 0.6, None),
        (-19.7926, 1.1, (2.001, 29.1)),
        (-37.5637, 19.869, None),
        (0.0, 2.0, (1.5168, 64.2)),  # 30
        (0.0, 2.0, None),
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
