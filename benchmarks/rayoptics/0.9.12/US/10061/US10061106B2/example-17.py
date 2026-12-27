"""US10061106B2/example-17: zoom lens, 17 elements, 12.36 to 97.98 mm, f/4.07 to 4.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26, d29
    1: (12.36, 4.07, 0.75, 36.27, 2.47, 4.96, 12.51),
    2: (34.63, 4.08, 24.75, 13.05, 10.8, 12.34, 12.08),
    3: (97.98, 4.08, 53.6, 1.3, 21.04, 12.8, 11.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.25898e-07, 4.22819e-08, -8.98072e-11, 1.00869e-13, 0.0),
    7: (0.0, -1.8877e-05, -6.85675e-09, 2.53859e-10, -1.95293e-12, 2.06991e-14),
    14: (0.0, -1.05225e-05, -1.99885e-08, -3.857396e-11, 3.6445e-13, 0.0),
    15: (0.0, 1.05698e-05, -3.47712e-08, 7.58436e-11, 0.0, 0.0),
    23: (0.0, 7.69926e-06, 8.54623e-10, -3.49269e-11, 0.0, 0.0),
    29: (0.0, 2.6015e-06, -5.8387e-08, 1.49538e-10, -3.65912e-13, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.583, 2.5, (1.85478, 24.8)),  # 1
        (67.801, 7.15, (1.497, 81.54)),
        (0.0, 0.15, None),
        (61.858, 4.97, (1.497, 81.54)),
        (174.464, d5, None),  # 5
        (287.786, 1.65, (1.88227, 37.18)),
        (14.613, 7.38, None),
        (-23.154, 1.0, (1.59282, 68.63)),
        (31.923, 4.85, (2.00069, 25.46)),
        (-43.491, 1.35, None),  # 10
        (-22.987, 1.2, (1.83481, 42.71)),
        (-55.345, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (24.239, 4.37, (1.58253, 59.32)),
        (-431.399, 4.59, None),  # 15
        (52.169, 3.55, (1.43875, 94.93)),
        (-51.001, 0.1, None),
        (43.97, 1.0, (1.91082, 35.25)),
        (15.684, 3.73, (1.497, 81.54)),
        (46.399, 1.1, None),  # 20
        (25.066, 0.8, (1.85478, 24.8)),
        (17.519, 4.99, (1.58253, 59.32)),
        (-71.142, d23, None),
        (110.789, 0.9, (1.83481, 42.71)),
        (11.274, 3.07, (1.8081, 22.76)),  # 25
        (17.325, d26, None),
        (30.229, 1.2, (2.001, 29.13)),
        (21.475, 9.15, (1.51593, 64.25)),
        (-32.812, d29, None),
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
