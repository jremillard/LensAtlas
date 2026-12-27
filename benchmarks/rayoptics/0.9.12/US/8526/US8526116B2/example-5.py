"""US8526116B2/example-5: zoom lens, 11 elements, 4.99 to 47.88 mm, f/3.91 to 6.9. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d14, d15, d20, d22
    1: (4.99, 3.91, 0.5, 13.85, 5.21, 9.48, 1.26),
    2: (14.45, 6.09, 6.93, 7.45, 1.51, 11.0, 3.44),
    3: (47.88, 6.9, 13.61, 0.78, 0.93, 3.66, 11.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.21636e-05, 4.12593e-07, -2.50862e-09, -1.75695e-11),
    6: (0.0, 4.07273e-06, 2.6801e-07, -2.66164e-10, -2.4567e-11),
    11: (0.0, 1.06235e-03, -1.54699e-04, 2.15426e-06, 0.0),
    12: (0.0, 5.36376e-04, -1.51632e-04, 2.92988e-06, 0.0),
    16: (0.0, -1.44787e-04, 1.0296e-06, -2.96739e-07, 4.74654e-09),
    17: (0.0, 3.97649e-04, 4.43858e-06, -3.76271e-07, 0.0),
    20: (0.0, 4.89562e-05, -2.75931e-06, -8.79122e-08, 2.63682e-09),
    23: (0.0, 2.89414e-05, 3.60745e-05, -2.55996e-06, 6.59659e-10),
    24: (0.0, 4.73922e-04, 1.68428e-04, -1.28948e-05, 2.17813e-07),
}  # fmt: skip


def rows(d8, d14, d15, d20, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-34.017, 0.6, (1.91082, 35.25)),  # 1
        (26.036, 1.3, None),
        (0.0, 12.5, (1.90366, 31.32)),
        (0.0, 0.2, None),
        (34.353, 2.71, (1.4971, 81.56)),  # 5
        (-16.38, 0.2, None),
        (13.188, 2.19, (1.497, 81.61)),
        (4859.001, d8, None),
        (23.759, 0.45, (1.883, 40.76)),
        (4.417, 2.23, None),  # 10
        (-13.541, 0.54, (1.7432, 49.29)),
        (-119.194, 0.31, None),
        (15.321, 1.29, (1.94595, 17.98)),
        (-2927.944, d14, None),
        (0.0, d15, None),  # 15: stop
        (6.924, 3.02, (1.58313, 59.38)),
        (-181.891, 1.68, None),
        (57.499, 0.81, (1.91082, 35.25)),
        (5.604, 2.49, (1.4971, 81.56)),
        (-8.552, d20, None),  # 20
        (-9.659, 0.4, (1.883, 40.76)),
        (207.971, d22, None),
        (30.0, 1.96, (1.53071, 55.69)),
        (-12.866, 0.6, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
