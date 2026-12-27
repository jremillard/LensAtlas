"""US8804249B2/example-11: zoom lens, 8 elements, 5.06 to 19.43 mm, f/2.05 to 2.98. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16
    1: (5.06, 2.05, 0.3, 18.35, 6.19, 3.0),
    2: (9.82, 2.44, 5.8, 7.5, 7.45, 5.28),
    3: (19.43, 2.98, 13.79, 1.45, 10.41, 7.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.30165e-04, -1.15925e-06, -2.79567e-08),
    11: (0.0, 9.05424e-05, 5.46552e-07, 0.0),
    15: (0.0, -1.77126e-04, 9.1794e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.118, 2.12, (1.497, 81.54)),  # 1
        (-185.547, d2, None),
        (158.65, 0.7, (1.883, 40.76)),
        (7.484, 3.39, None),
        (-23.072, 0.6, (1.883, 40.76)),  # 5
        (81.972, 0.2, None),
        (19.828, 1.47, (1.92286, 18.9)),
        (-140.176, d8, None),
        (0.0, 0.1, None),  # 9: stop
        (7.8, 1.83, (1.58313, 59.38)),  # 10
        (-32.444, 0.1, None),
        (6.925, 2.0, (1.883, 40.76)),
        (31.679, 0.45, (1.8081, 22.76)),
        (4.235, d14, None),
        (9.22, 1.8, (1.52542, 55.78)),  # 15
        (70.0, d16, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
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
