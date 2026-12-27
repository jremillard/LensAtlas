"""US8665530B2/example-2: zoom lens, 10 elements, 6.65 to 14.63 mm, f/3.49 to 4.9. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d12, d15, d19, d21, d26
    1: (6.65, 3.49, 0.4, 5.59, 4.31, 4.03, 2.18, 1.041488),
    2: (11.25, 4.44, 2.64, 3.35, 2.08, 3.68, 4.76, 0.993652),
    3: (19.02, 4.95, 5.59, 0.4, 1.0, 3.8, 5.72, 0.979739),
    4: (8.65, 3.94, 1.53, 4.45, 3.21, 3.78, 3.53, 1.030164),
    5: (14.63, 4.9, 3.84, 2.14, 1.12, 3.73, 5.68, 0.978286),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-2.954, 5.02895e-05, -1.18713e-06, 0.0),
    13: (-1.969, 1.04106e-04, -1.38113e-05, 0.0),
    16: (-2.313, 1.74342e-03, -4.00607e-05, 0.0),
    17: (0.413, 1.62982e-03, -3.1642e-05, 0.0),
    20: (5.0, -8.14081e-05, -1.2785e-04, 0.0),
    23: (4.067, 2.12756e-03, -1.34525e-04, 3.63385e-06),
}  # fmt: skip


def rows(d7, d12, d15, d19, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (103.342, 0.7, (1.92286, 18.9)),
        (10.488, 1.2, None),
        (0.0, 7.3, (1.84666, 23.78)),
        (0.0, 0.2, None),  # 5
        (13.136, 1.61, (1.8061, 40.88)),
        (-17.578, d7, None),
        (-22.899, 0.5, (1.883, 40.76)),
        (16.472, 0.45, None),
        (-25.339, 0.5, (1.788, 47.37)),  # 10
        (8.666, 1.11, (1.92286, 18.9)),
        (29.546, d12, None),
        (14.923, 0.85, (1.53071, 55.69)),
        (0.0, 0.4, None),
        (0.0, d15, None),  # 15: stop
        (4.4, 2.58, (1.497, 81.54)),
        (-8.027, 0.68, None),
        (6.921, 0.78, (1.84666, 23.78)),
        (3.449, d19, None),
        (-20.0, 0.6, (1.63493, 23.9)),  # 20
        (14.353, d21, None),
        (49.709, 1.84, (1.53071, 55.69)),
        (-11.0, 0.0, None),
        (0.0, 0.2, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, d26, None),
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
