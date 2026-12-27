"""US10061106B2/example-1: zoom lens, 17 elements, 12.36 to 97.98 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.36, 4.08, 0.72, 37.65, 2.44, 4.87),
    2: (34.62, 4.08, 25.09, 13.89, 10.11, 12.72),
    3: (97.98, 4.08, 53.6, 1.3, 20.2, 12.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -7.50532e-06, 1.23396e-07, -4.26522e-10, 6.20739e-13, 0.0, 0.0),
    7: (0.0, -3.12688e-05, 6.45994e-08, -5.06358e-10, 1.39139e-11, -1.22469e-13, 3.55245e-16),
    14: (0.0, -1.21943e-05, -3.40663e-08, -3.0461e-11, 4.72594e-13, 0.0, 0.0),
    15: (0.0, 7.50787e-06, -4.91245e-08, 9.97723e-11, 0.0, 0.0, 0.0),
    23: (0.0, 7.7695e-06, -7.45428e-09, -5.82084e-11, 0.0, 0.0, 0.0),
    29: (0.0, 3.64978e-06, -5.98934e-08, 1.63111e-10, -4.69751e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (94.387, 2.5, (1.85478, 24.8)),  # 1
        (67.783, 7.13, (1.497, 81.54)),
        (0.0, 0.15, None),
        (61.099, 5.02, (1.497, 81.54)),
        (172.659, d5, None),  # 5
        (231.854, 1.65, (1.88227, 37.18)),
        (14.124, 7.35, None),
        (-22.507, 1.0, (1.59282, 68.62)),
        (32.319, 4.23, (2.00069, 25.46)),
        (-44.031, 1.39, None),  # 10
        (-21.208, 1.2, (1.83481, 42.73)),
        (-40.812, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (24.286, 4.49, (1.58253, 59.32)),
        (-700.0, 4.37, None),  # 15
        (56.643, 3.37, (1.497, 81.54)),
        (-56.643, 0.5, None),
        (43.59, 1.0, (1.91082, 35.25)),
        (15.142, 4.13, (1.497, 81.54)),
        (47.223, 1.2, None),  # 20
        (24.303, 0.8, (1.85478, 24.8)),
        (16.8, 5.1, (1.58253, 59.32)),
        (-71.5, d23, None),
        (188.666, 0.9, (1.83481, 42.73)),
        (11.201, 3.1, (1.80809, 22.76)),  # 25
        (18.472, d26, None),
        (30.0, 1.2, (2.001, 29.13)),
        (20.454, 9.46, (1.51593, 64.25)),
        (-31.238, 12.22, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 30
        (0.0, 0.8, None),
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
