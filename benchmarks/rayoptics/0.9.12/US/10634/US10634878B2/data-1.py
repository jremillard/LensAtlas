"""US10634878B2/data-1: zoom lens, 9 elements, 15.45 to 43.7 mm, f/2.88 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d13, d17, d19
    1: (15.45, 2.88, 20.75, 1.87, 5.35, 5.42, 7.93),
    2: (26.05, 4.0, 7.77, 1.94, 6.98, 15.57, 6.39),
    3: (43.7, 5.77, 2.12, 0.1, 10.31, 31.32, 3.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.29993e-05, -2.10057e-07, 1.0597e-09, 0.0),
    4: (0.0, -3.26997e-05, -2.89658e-07, 1.75014e-09, -2.31976e-12),
    8: (0.0, -6.50277e-05, -5.56369e-07, -4.17807e-09, 0.0),
    9: (0.0, 2.15406e-05, -2.86214e-07, 0.0, 0.0),
    15: (0.0, 2.53751e-06, -4.54443e-08, -1.37807e-10, 0.0),
    18: (0.0, -2.39006e-05, 1.71586e-08, 0.0, 0.0),
    19: (0.0, 3.74727e-05, -1.29539e-07, 3.60781e-10, 0.0),
}  # fmt: skip


def rows(d6, d7, d13, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.385, 0.85, (1.95375, 32.3)),  # 1
        (15.467, 4.37, None),
        (69.59, 1.4, (1.58254, 59.4)),
        (30.598, 0.15, None),
        (22.015, 2.13, (1.95906, 17.5)),  # 5
        (43.965, d6, None),
        (0.0, d7, None),  # 7: stop
        (13.218, 2.67, (1.6935, 53.2)),
        (-451.693, 0.85, None),
        (19.036, 2.88, (2.001, 29.1)),  # 10
        (-13.619, 0.6, (1.85478, 24.8)),
        (8.657, 2.0, None),
        (0.0, d13, None),
        (432.415, 2.05, (1.76802, 49.2)),
        (-25.201, 2.65, None),  # 15
        (-24.719, 0.7, (1.8061, 33.3)),
        (-79.764, d17, None),
        (-71.0, 3.6, (1.5316, 55.8)),
        (-19.774, d19, None),
        (0.0, 1.33, (1.51633, 64.1)),  # 20
        (0.0, 0.5, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
print(json.dumps(out))
