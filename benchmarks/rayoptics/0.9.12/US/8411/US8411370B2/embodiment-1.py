"""US8411370B2/embodiment-1: zoom lens, 10 elements, 4.8 to 51.78 mm, f/2.88 to 4.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19
    1: (4.8, 2.88, 0.35, 10.55, 4.83, 5.384),
    2: (15.68, 3.85, 10.037, 3.528, 6.995, 9.736),
    3: (51.78, 4.6, 18.992, 0.4, 16.301, 4.713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-6.77554, 2.27088e-03, -1.23885e-04, 2.74355e-06, -2.44033e-08),
    7: (0.0, 2.27171e-03, 1.89868e-05, 3.25971e-06, -4.6772e-07),
    10: (2.03508, -2.02242e-03, 1.24485e-04, -8.09854e-06, 0.0),
    11: (0.0, -1.29065e-03, 1.04114e-04, -6.95652e-06, 1.16616e-07),
    13: (0.0, -7.93622e-04, -5.01239e-06, -1.30555e-06, 0.0),
    18: (0.0, -7.14427e-05, 2.36706e-06, -1.836e-08, -7.77964e-10),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.931, 0.7, (1.92286, 20.88)),  # 1
        (24.694, 2.319, (1.59282, 68.624)),
        (307.961, 0.15, None),
        (21.627, 2.009, (1.72916, 54.674)),
        (65.674, d5, None),  # 5
        (186.547, 0.4, (1.80139, 45.45)),
        (5.402, 2.502, None),
        (-21.5, 0.45, (1.8042, 46.503)),
        (9.637, 0.2, None),
        (8.0, 1.29, (2.0017, 19.324)),  # 10
        (25.608, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (4.724, 2.25, (1.68893, 31.161)),
        (12.655, 0.75, (1.94595, 17.98)),
        (4.886, 0.355, None),  # 15
        (10.394, 1.32, (1.618, 63.39)),
        (-10.394, d17, None),
        (10.719, 1.6, (1.4971, 81.56)),
        (50.0, d19, None),
        (0.0, 0.3, (1.5168, 64.2)),  # 20
        (0.0, 1.0, None),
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
