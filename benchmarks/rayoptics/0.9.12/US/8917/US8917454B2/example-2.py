"""US8917454B2/example-2: zoom lens, 5 elements, 7.38 to 20.88 mm, f/4.15 to 6.71. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (7.38, 4.15, 15.84, 7.96),
    2: (20.88, 6.71, 1.64, 21.7),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-9.3339294, 2.5107278e-03, -3.6268458e-04, 1.2116937e-04, 2.6557626e-05, -1.2974093e-05, -1.5646287e-06, 6.9574088e-07, 1.9236761e-08, -1.8182643e-08, 1.246809e-09),
    2: (-0.7049539, 1.0759732e-03, 2.0269487e-03, -9.3407823e-04, 4.1157299e-04, -6.4819695e-05, -2.2852046e-06, 6.9574462e-07, 7.3489816e-08, 1.6887523e-08, -4.6889814e-09),
    4: (-0.8190069, 2.0720108e-04, -8.546598e-04, 3.8595986e-04, -1.2466395e-04, 4.7550974e-06, 3.8952897e-06, -2.7400221e-07, -4.7370666e-08, -8.6512233e-09, 1.9721267e-09),
    6: (-6.2520007, -7.4536474e-04, 3.8433786e-03, -1.3119434e-03, 2.7815655e-04, 3.6053899e-05, -7.653128e-06, -1.2136056e-05, 2.7897433e-06, 0.0, 0.0),
    8: (-6.6043743, 3.4600106e-03, -4.8935727e-04, 1.1759613e-03, -4.0586198e-04, -1.3281129e-04, 1.4338953e-05, 3.5840287e-05, -7.6399851e-06, 0.0, 0.0),
    9: (-1.5555402, 3.4788651e-03, 1.7012768e-03, 4.4636169e-04, -5.0187279e-04, -3.8004709e-05, 3.2438577e-05, 1.7720453e-05, -4.1672083e-06, 0.0, 0.0),
    10: (-9.4990841, 3.5272674e-03, 1.2313817e-04, -2.3282924e-04, -1.5781765e-05, -1.5071274e-05, -3.3652124e-06, -4.8960441e-06, 3.9463872e-06, 0.0, 0.0),
    11: (-2.9855906, 3.4017878e-03, -9.0232225e-04, 1.6516071e-04, 9.0857612e-06, -2.2665629e-05, -8.560438e-06, 5.2633004e-07, 1.7768476e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-36.1723, 1.5, (1.53389, 56)),  # 1
        (5.6, 2.55, None),
        (12.8834, 2.0, (1.63355, 23.6)),
        (27.2216, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (6.4362, 2.8, (1.53389, 56)),
        (-13.9341, 0.1, None),
        (-20.4829, 1.5, (1.63355, 23.6)),
        (19.5276, 2.89, None),
        (-36.9597, 1.3, (1.53389, 56)),  # 10
        (-13.2374, d11, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 5.69, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
