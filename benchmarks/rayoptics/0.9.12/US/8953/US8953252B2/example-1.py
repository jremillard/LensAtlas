"""US8953252B2/example-1: zoom lens, 8 elements, 4.51 to 20.51 mm, f/3.49 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d15, d17
    1: (4.51, 3.49, 0.3, 10.4, 3.74, 3.97),
    2: (12.39, 5.55, 5.29, 3.91, 11.99, 2.63),
    3: (33.72, 6.5, 15.66, 0.1, 15.26, 3.0),
    4: (7.9, 4.77, 0.78, 5.87, 9.2, 2.79),
    5: (20.51, 6.5, 10.01, 2.13, 15.31, 2.24),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.76559e-04, -2.73396e-06, 8.43045e-07),
    10: (0.0, -6.62891e-04, 0.0, 0.0),
    12: (0.0, -2.32754e-03, -2.99006e-04, 0.0),
    15: (0.0, 2.1806e-03, 0.0, 0.0),
    17: (0.0, 6.17223e-04, -1.10727e-05, 0.0),
}  # fmt: skip


def rows(d4, d10, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.468, 0.7, (1.63493, 23.9)),  # 1
        (11.322, 0.1, None),
        (11.841, 2.62, (1.53071, 55.69)),
        (-244.182, d4, None),
        (-147.785, 0.29, (1.788, 47.37)),  # 5
        (5.078, 1.81, None),
        (61.353, 0.6, (1.53071, 55.69)),
        (6.13, 0.1, None),
        (6.415, 1.67, (1.63493, 23.9)),
        (39.748, d10, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (3.336, 1.32, (1.58313, 59.38)),
        (-15.912, 0.1, None),
        (6.7, 0.7, (1.63493, 23.9)),
        (2.712, d15, None),  # 15
        (-119.29, 1.25, (1.53071, 55.69)),
        (-9.547, d17, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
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
