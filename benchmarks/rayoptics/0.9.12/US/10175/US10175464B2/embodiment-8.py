"""US10175464B2/embodiment-8: zoom lens, 10 elements, 15.45 to 44.45 mm, f/3.58 to 6.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18
    1: (15.45, 3.58, 24.49, 1.5, 6.22, 4.05),
    2: (30.0, 4.96, 7.1, 2.65, 5.07, 16.16),
    3: (44.45, 6.44, 1.66, 3.04, 4.68, 29.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -5.68175e-05, 5.45347e-07, -6.57928e-09, 5.78459e-11, -2.54252e-13),
    4: (0.0, -8.63252e-05, 4.5944e-07, -6.0124e-09, 4.24996e-11, -2.01423e-13),
    13: (0.0, -2.34601e-04, -4.86415e-06, 4.0678e-07, -8.54092e-09, 0.0),
    14: (0.0, -1.06387e-04, -3.29772e-06, 4.04274e-07, -9.45901e-09, 0.0),
    17: (0.0, -2.3414e-04, 1.26198e-05, -9.96591e-07, 3.44462e-08, -4.36551e-10),
    18: (0.0, -9.1218e-05, 7.47765e-06, -4.31892e-07, 1.19972e-08, -1.18378e-10),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.569, 1.5, (1.804, 46.6)),  # 1
        (12.353, 7.28, None),
        (153.534, 2.0, (1.52996, 55.8)),
        (50.477, 0.2, None),
        (38.046, 1.92, (1.92286, 18.9)),  # 5
        (75.889, d6, None),
        (421.12, 1.48, (1.48749, 70.2)),
        (-40.209, 1.0, None),
        (12.112, 3.25, (1.6935, 53.2)),
        (-204.584, 0.93, (1.84666, 23.9)),  # 10
        (34.799, 1.85, None),
        (0.0, 1.75, None),  # 12: stop
        (106.057, 1.67, (1.58313, 59.4)),
        (-27.812, d14, None),
        (49.041, 0.7, (1.90366, 31.3)),  # 15
        (15.648, d16, None),
        (-16.765, 1.3, (1.52996, 55.8)),
        (-25.988, d18, None),
        (-77.439, 3.99, (1.61405, 55)),
        (-25.775, 0.2, None),  # 20
        (0.0, 10.6, None),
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
    # From surface 20, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[19:-1])
    )
print(json.dumps(out))
