"""US9946054B2/example-8: zoom lens, 16 elements, 3.69 to 276.75 mm, f/3.3 to 6.9. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d14, d15, d22, d25, d28, d30
    1: (3.69, 3.3, 0.61, 43.09, 3.56, 2.45, 2.58, 8.37, 1.49),
    2: (31.99, 5.7, 50.34, 3.89, 6.1, 13.73, 9.4, 13.29, 2.54),
    3: (276.75, 6.9, 78.51, 0.62, 0.46, 20.59, 22.29, 2.61, 1.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -3.79769e-05, -2.23452e-06, -1.20963e-08),
    17: (0.0, 8.38291e-05, -3.00299e-06, 0.0),
}  # fmt: skip


def rows(d6, d14, d15, d22, d25, d28, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (109.24, 1.5, (1.91082, 35.3)),  # 1
        (63.423, 0.95, None),
        (77.51, 4.2, (1.497, 81.5)),
        (-372.197, 0.05, None),
        (47.699, 4.95, (1.43875, 94.9)),  # 5
        (490.395, d6, None),
        (-481.139, 0.69, (1.83481, 42.7)),
        (9.025, 3.7, None),
        (-67.315, 0.55, (1.804, 46.6)),
        (89.965, 1.67, None),  # 10
        (-18.31, 0.55, (1.83481, 42.7)),
        (-77.206, 0.05, None),
        (36.67, 1.71, (1.95906, 17.5)),
        (-73.395, d14, None),
        (0.0, d15, None),  # 15: stop
        (10.354, 2.76, (1.55332, 71.7)),
        (-540.608, 2.27, None),
        (29.469, 0.5, (1.7725, 49.6)),
        (9.977, 0.45, None),
        (12.5, 0.5, (1.80518, 25.4)),  # 20
        (9.075, 3.68, (1.497, 81.5)),
        (-20.052, d22, None),
        (-57.514, 0.35, (1.7725, 49.6)),
        (10.615, 1.25, (1.6727, 32.1)),
        (59.741, d25, None),  # 25
        (23.478, 2.8, (1.7432, 49.3)),
        (-17.217, 0.46, (1.95906, 17.5)),
        (-32.674, d28, None),
        (-33.0, 0.5, (1.51633, 64.1)),
        (-94.5, d30, None),  # 30
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.4, None),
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
print(json.dumps(out))
