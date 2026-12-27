"""US9146387B2/example-7: zoom lens, 13 elements, 2.39 to 133.15 mm, f/1.85 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d14, d15, d21, d24
    1: (2.39, 1.85, 0.65, 39.13, 15.0, 9.45, 3.89),
    2: (46.91, 4.62, 35.77, 5.0, 2.7, 8.44, 16.23),
    3: (133.15, 5.0, 40.55, 1.26, 1.5, 16.09, 8.72),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.242653, 6.79112e-06, -7.29594e-07, 4.29583e-08),
    17: (1255.26, 8.88002e-05, -8.15432e-07, 6.31836e-08),
    22: (1.87751, -7.18742e-05, -4.58043e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (105.193, 1.5, (1.84666, 23.9)),  # 1
        (47.145, 5.01, (1.497, 81.5)),
        (466.519, 0.15, None),
        (55.476, 3.76, (1.497, 81.5)),
        (459.47, 0.15, None),  # 5
        (41.653, 3.07, (1.83481, 42.7)),
        (96.217, d7, None),
        (84.395, 0.6, (2.001, 29.1)),
        (7.023, 4.45, None),
        (-21.404, 0.5, (1.883, 40.8)),  # 10
        (33.648, 0.1, None),
        (15.831, 2.2, (2.10205, 16.8)),
        (-37.876, 0.5, (2.001, 29.1)),
        (35.177, d14, None),
        (0.0, d15, None),  # 15: stop
        (11.403, 3.27, (1.58313, 59.4)),
        (-226.293, 3.74, None),
        (36.772, 0.6, (2.001, 29.1)),
        (10.85, 0.31, None),
        (14.438, 2.6, (1.51823, 58.9)),  # 20
        (-53.321, d21, None),
        (16.791, 2.69, (1.59201, 67)),
        (-18.601, 0.5, (1.92286, 18.9)),
        (-28.368, d24, None),
        (0.0, 1.85, (1.51633, 64.1)),  # 25
        (0.0, 3.91, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
print(json.dumps(out))
