"""US8767312B2/example-3: zoom lens, 9 elements, 5.41 to 52.098 mm, f/3.95 to 6.27. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (5.41, 3.954, 0.251, 16.156, 6.983, 3.132),
    2: (16.789, 5.381, 5.387, 5.931, 6.124, 10.028),
    3: (52.098, 6.271, 11.468, 0.8, 15.104, 5.015),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.14759e-05, 2.21108e-08, -1.31981e-09, 1.18716e-11),
    7: (1.861, -1.49755e-03, 3.7289e-05, -9.74767e-07, 0.0),
    8: (-1.68, -6.84639e-04, 4.18018e-05, -5.50154e-07, 0.0),
    11: (0.0, -7.39357e-04, 2.58199e-05, 0.0, 0.0),
    12: (0.0, 2.67649e-04, -5.51889e-06, 1.17249e-05, -1.05257e-06),
    16: (0.0, -6.64758e-04, 3.07346e-05, -2.37901e-06, 0.0),
    17: (0.0, -5.81441e-04, 2.07326e-05, -1.99372e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (14.2782, 0.6502, (1.94595, 17.98)),  # 1
        (11.2423, 3.0229, (1.6779, 55.34)),
        (-73816.9294, d3, None),
        (82.6376, 0.6393, (1.883, 40.76)),
        (5.118, 2.1872, None),  # 5
        (-38.9398, 0.5643, (1.7432, 49.34)),
        (9.3716, 0.3633, None),
        (6.6523, 1.2348, (1.6298, 19.2)),
        (48.8218, d9, None),
        (0.0, -0.35, None),  # 10: stop
        (5.677, 1.5, (1.51633, 64.14)),
        (-13.6326, 0.1, None),
        (4.3843, 1.4155, (1.6779, 50.72)),
        (13.8824, 0.3961, (2.0033, 28.27)),
        (3.3901, d15, None),  # 15
        (13.8743, 1.6, (1.497, 81.54)),
        (-908.1765, d17, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.504, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
print(json.dumps(out))
