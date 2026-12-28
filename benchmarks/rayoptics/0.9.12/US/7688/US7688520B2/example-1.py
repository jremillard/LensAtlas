"""US7688520B2/example-1: zoom lens, 11 elements, 6.22 to 29.89 mm, f/2.88 to 4.57. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d20, d22
    1: (6.22, 2.88, 0.3, 17.49, 4.77, 5.58),
    2: (13.52, 3.49, 8.78, 6.04, 5.49, 10.26),
    3: (29.89, 4.57, 20.58, 2.08, 16.35, 8.99),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8
    13: (1.43178, -0.000201411, -1.69744e-06, 2.82246e-08),
    14: (-0.618021, 0.000113642, -6.7066e-07, 5.94851e-08),
}  # fmt: skip


def rows(d3, d11, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.364, 1.2, (1.84666, 23.9)),  # 1
        (20.088, 4.0, (1.7725, 49.6)),
        (66.608, d3, None),
        (21.154, 0.95, (1.883, 40.8)),
        (7.854, 2.52, None),  # 5
        (17.211, 0.9, (1.883, 40.8)),
        (8.731, 3.14, None),
        (-24.403, 0.8, (1.804, 46.6)),
        (166.576, 0.2, None),
        (16.917, 1.8, (1.92286, 18.9)),  # 10
        (94.775, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (12.089, 2.2, (1.58313, 59.4)),
        (-21.698, 0.2, None),
        (6.003, 2.4, (1.48749, 70.2)),  # 15
        (13.648, 0.7, (2.00069, 25.5)),
        (5.537, 1.46, None),
        (-19.438, 1.2, (1.48749, 70.2)),
        (-10.131, 0.5, None),
        (0.0, d20, None),  # 20
        (15.301, 2.0, (1.48749, 70.2)),
        (109.326, d22, None),
        (0.0, 1.1, (1.51633, 64.1)),
        (0.0, 0.6, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
