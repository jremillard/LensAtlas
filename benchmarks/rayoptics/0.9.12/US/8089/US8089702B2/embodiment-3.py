"""US8089702B2/embodiment-3: zoom lens, 11 elements, 6.206 to 23.033 mm, f/3.66 to 4.73. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d13, d17, d20
    1: (6.206, 3.66, 0.4, 6.854, 7.66, 1.066),
    2: (10.656, 3.83, 3.8, 3.454, 4.88, 3.845),
    3: (23.033, 4.73, 6.854, 0.4, 0.615, 8.111),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.037, -1.198e-04, 8.274e-08, 3.048e-08, -3.256e-09),
    6: (0.767, 1.587e-05, 1.371e-06, -2.358e-08, -2.035e-09),
    7: (0.0, 8.492e-05, -2.293e-06, 6.614e-07, -1.816e-08),
    8: (0.0, -3.211e-04, -4.123e-07, -5.47e-07, 1.402e-07),
    14: (-1.864, -9.157e-05, 1.751e-06, 3.719e-07, 6.864e-09),
    15: (-1.06, 6.838e-05, 2.363e-06, 1.449e-07, 1.596e-08),
    18: (0.0, -1.029e-04, 6.784e-06, -4.228e-07, 2.385e-08),
}  # fmt: skip


def rows(d6, d13, d17, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.026, 0.75, (1.92286, 20.9)),  # 1: stop
        (10.619, 1.55, None),
        (0.0, 8.1, (1.90366, 42.984)),
        (0.0, 0.2, None),
        (11.097, 2.178, (1.6935, 53.2)),  # 5
        (-21.314, d6, None),
        (0.0, 0.6, (1.85135, 40.1)),
        (6.044, 0.795, None),
        (-20.944, 0.43, (1.834, 37.3)),
        (6.271, 1.54, (1.84666, 23.8)),  # 10
        (-12.075, 0.29, None),
        (-6.936, 0.43, (1.80611, 40.7)),
        (-74.614, d13, None),
        (13.176, 1.401, (1.58313, 59.5)),
        (-13.294, 0.2, None),  # 15
        (0.0, 1.5, None),
        (0.0, d17, None),
        (13.245, 2.772, (1.58313, 59.5)),
        (-5.497, 0.43, (1.8061, 33.3)),
        (-10.568, d20, None),  # 20
        (16.826, 0.43, (2.00069, 25.5)),
        (6.093, 1.673, None),
        (9.25, 1.878, (1.48749, 70.4)),
        (-94.034, 6.673, None),
        (0.0, 0.8, (1.5168, 64.2)),  # 25
        (0.0, 3.0, None),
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
