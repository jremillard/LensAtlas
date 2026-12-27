"""US8976459B2/example-7: zoom lens, 13 elements, 4.34 to 20.83 mm, f/1.37 to 2.02. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d20, d22
    1: (4.34, 1.37, 0.3, 19.75, 2.14, 1.54),
    2: (9.5, 1.67, 5.26, 5.53, 4.37, 2.54),
    3: (20.83, 2.02, 16.0, 1.1, 2.0, 8.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.39844e-04, 5.19733e-06, -6.51661e-08, -1.19572e-09),
    7: (0.0, -4.37848e-04, 7.1655e-06, -1.58783e-07, 4.7222e-10),
    11: (0.0, -1.21595e-04, 7.17284e-07, -5.09185e-08, 4.84229e-10),
    12: (0.0, 1.96881e-04, -3.33881e-07, -4.07449e-09, 0.0),
    20: (0.0, 2.78021e-05, -1.17742e-07, -4.27695e-08, 0.0),
    23: (0.0, -1.44164e-04, 2.24442e-06, -9.4401e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d20, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.091, 0.6, (1.94595, 17.98)),  # 1
        (19.0, 3.44, (1.7725, 49.6)),
        (98.244, d3, None),
        (70.756, 0.4, (1.883, 40.76)),
        (7.213, 4.43, None),  # 5
        (-27.371, 0.4, (1.7432, 49.34)),
        (58.476, 1.65, None),
        (47.768, 1.32, (1.94595, 17.98)),
        (-74.155, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (8.462, 2.35, (1.85135, 40.1)),
        (-314.277, 0.1, None),
        (43.533, 0.4, (1.5, 82)),
        (43.57, 0.1, None),
        (11.985, 1.08, (1.883, 40.76)),  # 15
        (20.634, 0.4, (1.8081, 22.76)),
        (5.882, 2.06, None),
        (21.641, 0.4, (1.8081, 22.76)),
        (8.617, 2.2, (1.59201, 67.02)),
        (-12.46, d20, None),  # 20
        (29.06, 0.4, (1.497, 81.54)),
        (11.076, d22, None),
        (11.866, 2.5, (1.58313, 59.38)),
        (30.0, 1.3, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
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
