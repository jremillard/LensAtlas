"""US10585267B2/example-6: zoom lens, 15 elements, 12.251 to 97.951 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d11, d15, d16, d23, d26
    1: (12.251, 4.08, 0.8, 2.99, 22.782, 10.5, 1.9, 4.26),
    2: (34.025, 4.08, 13.464, 3.239, 4.699, 5.0, 9.382, 13.809),
    3: (97.951, 4.08, 47.52, 2.801, 1.5, 1.3, 10.991, 24.271),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.236e-07, 6.0143e-08, 3.0622e-11, -6.9823e-13, 1.5838e-15),
    7: (0.0, -3.6994e-05, 1.1325e-07, -3.5345e-09, 3.6508e-11, -1.2961e-13),
    12: (0.0, 1.3607e-06, 2.2764e-07, -3.2791e-09, 3.3339e-11, -9.5857e-14),
    13: (0.0, 2.8066e-06, 6.4426e-08, 1.0847e-09, -2.9012e-11, 1.8275e-13),
    17: (0.0, -2.725e-05, 5.929e-09, -1.125e-10, -7.3152e-13, 0.0),
    18: (0.0, 2.6141e-05, -2.6576e-08, 3.98e-11, -3.6502e-13, 0.0),
    23: (0.0, 7.1177e-06, 2.8338e-08, 2.4501e-11, -9.9293e-13, 0.0),
    24: (0.0, 8.6652e-08, 4.0582e-08, -6.2832e-11, -6.4334e-12, 6.0521e-14),
    27: (0.0, 4.0536e-05, -8.8377e-08, 2.1475e-10, -2.3307e-14, 0.0),
    28: (0.0, 4.9247e-05, -1.5447e-07, 2.6056e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d16, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.874, 1.8, (1.90366, 31.32)),  # 1
        (44.473, 7.5, (1.497, 81.61)),
        (223.492, 0.2, None),
        (67.156, 4.5, (1.497, 81.61)),
        (317.135, d5, None),  # 5
        (500.0, 1.2, (1.80139, 45.45)),
        (13.394, 6.076, None),
        (-36.827, 1.1, (1.883, 40.76)),
        (95.549, 0.1, None),
        (47.753, 3.045, (1.85478, 24.8)),  # 10
        (-48.201, d11, None),
        (-14.182, 0.9, (1.497, 81.61)),
        (-36.408, 0.1, None),
        (-7631.451, 2.2, (1.8483, 24.21)),
        (-86.952, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (17.418, 6.119, (1.57491, 68.7)),
        (-41.79, 1.665, None),
        (35.829, 3.399, (1.497, 81.61)),
        (-11041.639, 0.1, None),  # 20
        (85.558, 0.8, (1.90876, 34.03)),
        (11.801, 6.7, (1.497, 81.61)),
        (-30.747, d23, None),
        (123.815, 0.7, (1.7432, 49.29)),
        (12.711, 2.1, (1.8081, 22.76)),  # 25
        (17.44, d26, None),
        (43.95, 4.5, (1.497, 81.61)),
        (-64.907, 15.482, None),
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
