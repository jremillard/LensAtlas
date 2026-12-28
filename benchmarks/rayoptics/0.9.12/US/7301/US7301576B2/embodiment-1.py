"""US7301576B2/embodiment-1: zoom lens, 9 elements, 3.315 to 9.504 mm, f/2.86 to 4.53. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d4, d8, d9, d14, d16, d20
    1: (3.31484, 2.8634, 0.71912, 4.66118, 3.98987, 0.99172, 0.86249, 0.64778),
    2: (5.61627, 3.5902, 2.82135, 2.5535, 2.38785, 2.60884, 0.86226, 0.63255),
    3: (9.50358, 4.5306, 4.73242, 0.64782, 0.7191, 4.26108, 0.86394, 0.64769),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (0.0, 0.0025676, -6.2005e-05, 1.189e-06),
    3: (0.0, -0.0013981, 7.4261e-06, 1.3153e-07),
    5: (0.0, -0.0022808, 0.0006674, -5.4806e-05),
    6: (0.0, -0.00504, 0.00092907, -0.00011383),
    10: (0.0, -0.0024253, -7.7e-05, -2.7271e-05),
    11: (0.0, 0.00054258, -8.1053e-05, -2.581e-06),
    17: (0.0, 0.00035183, 0.00011576, -2.5892e-05),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-6.8055, 5.904, (1.80518, 25.42)),  # 1
        (0.0, 0.108, None),
        (6.9176, 1.656, (1.788, 47.37)),
        (-26.3233, d4, None),
        (-8.8537, 0.576, (1.7432, 49.34)),  # 5
        (3.647, 0.432, None),
        (5.2606, 1.08, (1.84666, 23.78)),
        (21.8136, d8, None),
        (0.0, d9, None),  # 9: stop
        (7.4954, 4.2382, (1.6935, 53.21)),  # 10
        (-4.9961, 0.108, None),
        (6.0853, 1.7991, (1.51742, 52.43)),
        (-7.7353, 0.504, (1.84666, 23.78)),
        (2.988, d14, None),
        (4.3888, 1.296, (1.48749, 70.23)),  # 15
        (6.9896, d16, None),
        (6.3039, 1.296, (1.58423, 30.49)),
        (0.0, 0.504, None),
        (0.0, 0.432, (1.51633, 64.14)),
        (0.0, d20, None),  # 20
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
