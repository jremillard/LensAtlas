"""US8804249B2/example-16: zoom lens, 11 elements, 5.05 to 19.49 mm, f/1.85 to 2.62. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.05, 1.85, 0.3, 14.17, 2.6, 4.91),
    2: (9.5, 2.19, 3.32, 5.69, 3.97, 6.73),
    3: (19.49, 2.62, 9.28, 1.0, 7.89, 7.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.6353e-04, -1.51457e-06, -4.19498e-08),
    12: (0.0, 3.18502e-04, -2.91289e-06, 0.0),
    18: (0.0, -1.10803e-04, 4.21876e-06, 0.0),
    19: (0.0, -1.77167e-04, 1.46061e-06, -2.52604e-08),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.779, 0.8, (1.92286, 18.9)),  # 1
        (17.411, 2.61, (1.72916, 54.68)),
        (1672.968, d3, None),
        (198.06, 0.4, (1.883, 40.76)),
        (6.616, 3.44, None),  # 5
        (-20.344, 0.4, (1.72916, 54.68)),
        (29.684, 0.1, None),
        (15.786, 1.54, (1.92286, 18.9)),
        (0.0, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (7.373, 1.82, (1.7432, 49.29)),
        (-125.121, 0.1, None),
        (10.127, 1.48, (1.883, 40.76)),
        (140.547, 0.4, (1.84666, 23.78)),
        (5.398, 1.51, None),  # 15
        (-26.519, 0.4, (1.72825, 28.46)),
        (42.093, 1.21, (1.7432, 49.34)),
        (-11.553, d18, None),
        (11.201, 1.22, (1.52542, 55.78)),
        (33.333, d20, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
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
print(json.dumps(out))
