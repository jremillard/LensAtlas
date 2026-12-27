"""US12809137B2/example-11: zoom lens, 11 elements, 12.21 to 23.68 mm, f/5.16 to 6.93. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d17, d19, d21
    1: (12.21, 5.16, 18.61, 1.23, 4.88, 18.88),
    2: (17.27, 5.87, 7.76, 2.88, 6.04, 19.81),
    3: (23.68, 6.93, 1.39, 4.54, 12.93, 16.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.587709e-04, -1.1277355e-06, 3.6422008e-09, 0.0),
    4: (0.0, 6.6891819e-05, -5.034998e-07, -1.2516224e-08, -1.1669958e-10),
    5: (0.0, -2.4561559e-04, -9.7111551e-07, -7.9864755e-09, 1.2245401e-10),
    6: (0.0, -2.4428915e-04, -1.0468202e-06, 1.5049568e-08, -5.25997e-11),
    7: (0.0, -1.4300874e-04, -1.258388e-07, -3.8842063e-09, -4.8701887e-10),
    8: (0.0, -1.1721099e-04, -1.4729359e-07, 3.6461431e-08, -1.7166805e-09),
    17: (0.0, 1.2895451e-04, 2.9329475e-07, -7.2870323e-09, 1.9541e-10),
}  # fmt: skip


def rows(d6, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.8432, 0.9998, (1.48749, 70.24)),  # 1
        (12.4999, 4.7588, None),
        (60.3447, 1.5025, (1.53409, 55.87)),
        (9.5469, 6.0342, None),
        (55.7358, 2.7498, (1.66121, 20.35)),  # 5
        (168.6312, d6, None),
        (339.9584, 2.0002, (1.53409, 55.87)),
        (-17.7508, 7.8068, None),
        (0.0, 0.7416, None),  # 9: stop
        (9.9305, 2.7307, (1.43875, 94.66)),  # 10
        (-9.9354, 0.4918, (1.883, 39.22)),
        (33.621, 1.4243, None),
        (30.9337, 2.7498, (1.60342, 38.03)),
        (-10.0997, 0.0498, None),
        (56.6205, 2.5585, (1.52841, 76.45)),  # 15
        (-7.6603, 0.5002, (1.72916, 54.68)),
        (-32.3471, d17, None),
        (-104.2153, 0.4932, (1.77535, 50.31)),
        (13.689, d19, None),
        (-21.877, 1.7502, (1.48749, 70.24)),  # 20
        (-16.5444, d21, None),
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
