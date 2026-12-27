"""USRE47204E/example-2: zoom lens, 7 elements, 4.73 to 26.99 mm, f/3.39 to 6.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.73, 3.39, 16.56, 3.5, 3.16),
    2: (11.0, 5.23, 5.7, 10.91, 2.8),
    3: (26.99, 6.76, 0.6, 28.41, 2.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.79257e-04, 1.25179e-05, 0.0, 0.0),
    4: (0.0, -5.372e-04, 1.54835e-05, -2.17403e-07, -3.45431e-09),
    6: (0.0, -7.19399e-04, -3.58883e-05, 2.19726e-06, 0.0),
    7: (0.0, 4.15763e-04, -3.74428e-05, 3.1929e-06, 0.0),
    12: (0.0, 3.65546e-04, -6.06579e-06, 1.00058e-07, 0.0),
    13: (0.0, -7.96839e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-379.807, 0.5, (1.72916, 54.68)),  # 1
        (6.21, 1.86, None),
        (12.036, 1.87, (1.63493, 23.9)),
        (29.757, d4, None),
        (0.0, -0.1, None),  # 5: stop
        (5.617, 1.48, (1.5588, 62.55)),
        (-21.002, 0.1, None),
        (8.506, 1.75, (1.804, 46.57)),
        (-11.593, 0.4, (1.6668, 33.05)),
        (3.618, d10, None),  # 10
        (-83.333, 1.89, (1.53071, 55.69)),
        (-9.361, d12, None),
        (-75.0, 0.5, (1.53071, 55.69)),
        (-131.563, 0.4, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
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
