"""US8325423B2/example-7: zoom lens, 11 elements, 6.07 to 18.77 mm, f/1.85 to 2.38. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.07, 1.85, 0.3, 21.11, 3.77, 4.34),
    2: (12.73, 2.18, 7.57, 6.31, 6.69, 6.13),
    3: (23.52, 2.54, 16.03, 1.09, 12.3, 5.29),
    4: (8.24, 1.97, 2.83, 13.62, 4.76, 5.08),
    5: (18.77, 2.38, 12.94, 2.35, 9.41, 6.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.88874e-05, -1.28328e-06, 3.13845e-09, -8.86196e-11),
    7: (0.0, -7.29768e-05, -1.42649e-06, -9.39329e-09, 1.05903e-10),
    11: (0.0, -2.87417e-05, -3.33033e-07, -3.40624e-09, 0.0),
    12: (0.0, 9.32699e-05, -2.78366e-07, 0.0, 0.0),
    19: (0.0, 7.48009e-06, 1.9858e-07, -8.1078e-08, 0.0),
    20: (0.0, -2.49722e-05, -7.43539e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.493, 1.0, (1.94595, 17.98)),  # 1
        (24.819, 3.71, (1.816, 46.62)),
        (183.549, d3, None),
        (63.282, 1.0, (1.883, 40.76)),
        (8.498, 5.04, None),  # 5
        (-36.519, 0.8, (1.58313, 59.38)),
        (15.608, 1.32, None),
        (23.651, 2.08, (2.00069, 25.46)),
        (-188.878, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (11.952, 2.24, (1.6935, 53.21)),
        (-84.433, 0.0, None),
        (0.0, 0.1, None),
        (9.56, 2.44, (1.7725, 49.6)),
        (17.376, 0.7, (1.74, 28.3)),  # 15
        (6.253, 1.97, None),
        (-40.03, 0.7, (1.69895, 30.13)),
        (12.75, 2.61, (1.497, 81.61)),
        (-10.553, d19, None),
        (11.804, 2.55, (1.497, 81.54)),  # 20
        (71.445, d21, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.03, None),  # 25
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
