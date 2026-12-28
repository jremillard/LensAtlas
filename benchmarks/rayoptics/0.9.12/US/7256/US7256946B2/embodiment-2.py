"""US7256946B2/embodiment-2: zoom lens, 13 elements, 4.14 to 32.05 mm, f/2.9 to 3.93. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d18, d22, d24, d26
    1: (4.14, 2.9, 1.0, 16.499, 1.002, 1.51, 2.495, 1.090382),
    2: (11.5, 3.71, 13.59, 4.981, 1.642, 8.47, 2.737, 1.083187),
    3: (32.05, 3.93, 31.909, 1.0, 2.192, 16.406, 0.984, 1.070531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.0, -1.04756e-04, 2.07057e-07, 7.42278e-08, -1.3178e-09),
    14: (-1.0, -2.81949e-04, -6.23993e-06, -1.10578e-07, 0.0),
    15: (-1.0, 1.15469e-04, -6.14473e-06, 0.0, 0.0),
    21: (-1.0, -7.0504e-04, -1.1268e-05, -2.92203e-07, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.132, 1.0, (1.84666, 23.8)),  # 1
        (35.49, 4.88, (1.48749, 70.2)),
        (400.839, 0.1, None),
        (43.208, 3.16, (1.497, 81.5)),
        (149.15, d5, None),  # 5
        (42.056, 1.3, (1.83481, 42.7)),
        (7.452, 4.11, None),
        (-21.42, 1.25, (1.8047, 41)),
        (12.354, 2.16, None),
        (41.815, 2.49, (1.84666, 23.8)),  # 10
        (-17.511, 1.0, (1.7725, 49.6)),
        (-37.436, d12, None),
        (0.0, 0.8, None),  # 13: stop
        (10.372, 3.72, (1.5254, 70.4)),
        (-9.666, 0.14, None),  # 15
        (-27.271, 4.5, (1.497, 81.5)),
        (-6.583, 1.28, (1.84666, 23.8)),
        (-8.507, d18, None),
        (-9.788, 1.47, (1.48749, 70.2)),
        (-7.992, 1.37, None),  # 20
        (-17.081, 1.0, (1.83819, 24.8)),
        (12.32, d22, None),
        (17.694, 2.94, (1.5168, 64.2)),
        (-14.846, d24, None),
        (0.0, 1.22, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
