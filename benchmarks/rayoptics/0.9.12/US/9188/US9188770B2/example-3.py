"""US9188770B2/example-3: zoom lens, 12 elements, 5.04 to 52.41 mm, f/2.85 to 2.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d21, d23
    1: (5.04, 2.85, 0.84, 26.87, 2.25, 2.79, 4.17),
    2: (16.25, 2.85, 9.68, 10.97, 4.97, 5.73, 2.71),
    3: (52.41, 2.84, 17.33, 1.35, 6.32, 8.71, 1.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -3.95226e-05, 3.66462e-07, 0.0),
    13: (0.0, -6.71053e-05, 4.99533e-07, -1.73747e-09),
    14: (0.0, 1.98622e-04, 0.0, 0.0),
    23: (0.0, 3.86035e-04, -3.40258e-07, -3.8988e-08),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.959, 0.83, (1.92286, 20.88)),  # 1
        (27.869, 4.0, (1.497, 81.61)),
        (-351.994, 0.15, None),
        (21.575, 2.4, (1.59282, 68.63)),
        (71.413, d5, None),  # 5
        (-172.991, 0.4, (1.883, 40.76)),
        (9.158, 3.2, None),
        (-17.425, 0.4, (1.7433, 49.33)),
        (19.511, 0.3, None),
        (19.02, 1.65, (1.94595, 17.98)),  # 10
        (-130.076, d11, None),
        (0.0, 0.66, None),  # 12: stop
        (10.945, 2.58, (1.7433, 49.33)),
        (-36.192, 0.1, None),
        (10.654, 1.7, (1.51633, 64.14)),  # 15
        (36.952, 0.4, (1.8081, 22.76)),
        (7.957, 1.7, None),
        (64.297, 1.96, (1.497, 81.54)),
        (-11.42, d19, None),
        (200.0, 0.4, (1.51633, 64.14)),  # 20
        (8.05, d21, None),
        (41.283, 2.0, (1.53071, 55.6)),
        (-14.148, d23, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
