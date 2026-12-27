"""US12809137B2/example-19: zoom lens, 10 elements, 13.52 to 29.74 mm, f/4.61 to 5.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18
    1: (13.52, 4.61, 29.64, 1.94, 3.44, 7.51),
    2: (20.05, 5.12, 13.67, 3.53, 3.16, 9.53),
    3: (29.74, 5.65, 1.6, 6.51, 3.33, 9.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -3.3614432e-05, 5.4657374e-10, 1.1519429e-09, -1.4673234e-11, 0.0),
    6: (0.0, -4.7555765e-05, 2.5790496e-07, -1.6590025e-09, -4.2867523e-12, 0.0),
    13: (0.0, -1.1374329e-04, -1.9066192e-06, 1.2682754e-07, -4.3172848e-09, 0.0),
    14: (0.0, 4.8118646e-05, -2.2282568e-06, 1.1011527e-07, -3.2591354e-09, 0.0),
    17: (0.0, 2.6435091e-04, 2.4866697e-06, -1.6305953e-08, -1.5353388e-09, -1.39564e-14),
    18: (0.0, 2.2915341e-04, 2.7876554e-07, 5.9005483e-08, -2.3247486e-09, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.6978, 2.3375, (1.77535, 50.31)),  # 1
        (13.0007, 7.0841, None),
        (74.6114, 0.6249, (1.804, 46.53)),
        (22.2594, 3.0, None),
        (17.1985, 2.5663, (1.66121, 20.35)),  # 5
        (25.2829, d6, None),
        (33.8706, 2.3497, (1.77535, 50.31)),
        (-59.518, 1.4999, None),
        (0.0, 3.7499, None),  # 9: stop
        (21.3144, 3.7599, (1.497, 81.54)),  # 10
        (-10.093, 0.7, (1.95375, 32.32)),
        (-36.5657, 1.5362, None),
        (-694.2627, 2.6262, (1.54436, 56.03)),
        (-11.3668, d14, None),
        (1701.5868, 1.2498, (1.755, 52.32)),  # 15
        (10.555, d16, None),
        (-34.5615, 1.0002, (1.66121, 20.35)),
        (-21.6811, d18, None),
        (65.6032, 1.9762, (1.48749, 70.24)),
        (0.0, 10.4, None),  # 20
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
