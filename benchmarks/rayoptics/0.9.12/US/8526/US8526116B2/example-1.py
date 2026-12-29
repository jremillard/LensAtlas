"""US8526116B2/example-1: zoom lens, 11 elements, 4.94 to 47.75 mm, f/3.99 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d14, s14, d19, d21
    1: (4.94, 3.99, 0.5, 19.47, 13.17, 9.68, 1.11),
    2: (14.32, 6.39, 5.92, 8.95, 7.75, 12.49, 3.41),
    3: (47.75, 6.8, 12.9, 1.7, 0.78, 5.33, 10.83),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    5: (0.0, -8.77447e-05, 1.19932e-07, -4.22253e-09, 0.0),
    6: (0.0, -2.44399e-05, 1.40843e-08, -4.6664e-09, 0.0),
    9: (0.0, -0.00052916, 6.90232e-06, 7.8976e-08, 0.0),
    10: (0.0, -0.0016356, -8.13594e-05, 1.38576e-06, -4.45546e-07),
    16: (0.0, -0.000332461, -1.0306e-05, -1.5125e-07, 0.0),
    17: (0.0, 5.59151e-05, -1.14432e-05, 2.3568e-07, 0.0),
    20: (0.0, 0.00028693, 8.49386e-06, -1.19082e-07, 0.0),
    23: (0.0, -1.51026e-05, 1.42653e-05, -5.78961e-07, -1.52863e-08),
    24: (0.0, 0.00118036, -4.25065e-05, 1.45214e-06, -4.58349e-08),
}  # fmt: skip


def rows(d8, d14, s14, d19, d21):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-38.646, 0.6, (1.91082, 35.25)),  # 1
        (25.525, 1.38, None),
        (0.0, 12.5, (1.90366, 31.32)),
        (0.0, 0.2, None),
        (30.399, 2.41, (1.4971, 81.56)),  # 5
        (-19.351, 0.2, None),
        (13.699, 2.37, (1.497, 81.61)),
        (-101.298, d8, None),
        (23.42, 0.4, (1.85135, 40.1)),
        (3.9, 2.61, None),  # 10
        (-6.136, 0.4, (1.7725, 49.6)),
        (-10.96, 0.2, None),
        (21.168, 1.29, (1.92286, 20.88)),
        (-33.044, s14, None),
        (0.0, d14 - s14, None),  # 15: stop
        (6.156, 2.28, (1.58313, 59.38)),
        (-160, 2.2, None),
        (26.793, 0.4, (1.91082, 35.25)),
        (4.533, 2.5, (1.4971, 81.56)),
        (-14.522, d19, None),  # 20
        (-9.613, 0.4, (1.883, 40.76)),
        (154.684, d21, None),
        (20, 2.03, (1.53071, 55.69)),
        (-10.075, 0.6, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
