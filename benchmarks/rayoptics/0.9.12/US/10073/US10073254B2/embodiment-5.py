"""US10073254B2/embodiment-5: zoom lens, 15 elements, 4.41 to 6.46 mm, f/3.6 to 4.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d21, d24, d28
    1: (4.41, 3.6, 0.43, 29.11, 1.85, 1.45, 7.16),
    2: (11.26, 4.77, 9.05, 14.64, 2.56, 3.85, 13.69),
    3: (198.88, 8.14, 34.67, 0.92, 5.38, 24.79, 1.89),
    4: (87.32, 5.72, 31.92, 2.54, 5.92, 8.18, 17.61),
    5: (6.46, 4.08, 2.81, 21.43, 2.16, 2.25, 9.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0112221, -4.17324e-04, 1.59616e-05, -8.97615e-07),
    14: (0.0, -4.92637e-04, 4.80553e-05, -2.14142e-06),
    19: (0.0, -5.80059e-04, 1.06463e-04, -3.51172e-06),
    20: (0.0, -1.57166e-04, 5.62715e-05, 0.0),
    22: (0.0, -1.43529e-04, 2.04449e-05, -5.42712e-07),
    25: (-1.25514, -5.23205e-06, -5.03992e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d21, d24, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.683, 0.9, (1.91082, 35.3)),  # 1
        (27.82, 4.1, (1.497, 81.5)),
        (-427.985, 0.05, None),
        (27.918, 3.35, (1.59282, 68.6)),
        (220.238, d5, None),  # 5
        (219.052, 0.45, (1.83481, 42.7)),
        (6.067, 3.39, None),
        (-20.588, 0.35, (1.804, 46.6)),
        (20.588, 0.05, None),
        (12.227, 1.68, (1.92286, 18.9)),  # 10
        (108.527, d11, None),
        (0.0, -0.6, None),
        (7.162, 1.97, (1.4971, 81.6)),
        (64.492, 1.34, None),
        (0.0, 0.76, None),  # 15: stop
        (7.739, 1.0, (1.48749, 70.2)),
        (10.782, 0.3, (1.91082, 35.3)),
        (5.444, 0.35, None),
        (7.157, 1.8, (1.4971, 81.6)),
        (-83.211, 0.1, None),  # 20
        (0.0, d21, None),
        (-16.305, 0.4, (1.48749, 70.2)),
        (5.682, 0.95, (1.51742, 52.4)),
        (17.674, d24, None),
        (15.602, 3.5, (1.5316, 55.8)),  # 25
        (-13.129, 0.05, None),
        (-14.429, 0.5, (1.95906, 17.5)),
        (-20.516, d28, None),
        (-52.084, 1.0, (1.51633, 64.1)),
        (-26.106, 0.46, None),  # 30
        (0.0, 1.0, (1.51633, 64.1)),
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
print(json.dumps(out))
