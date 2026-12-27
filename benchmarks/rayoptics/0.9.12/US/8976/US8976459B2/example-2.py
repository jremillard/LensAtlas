"""US8976459B2/example-2: zoom lens, 13 elements, 4.4 to 21.12 mm, f/1.45 to 2.42. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d22, d24
    1: (4.4, 1.45, 0.3, 18.9, 3.7, 4.32),
    2: (9.64, 1.92, 5.38, 5.74, 6.62, 6.83),
    3: (21.12, 2.42, 14.74, 1.45, 13.49, 6.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.45273e-04, 7.56807e-06, -1.18154e-07, -1.2172e-09),
    7: (0.0, -5.08841e-04, 1.04589e-05, -2.72958e-07, 1.45489e-09),
    13: (0.0, -8.7087e-05, 1.18618e-06, -2.26295e-08, 0.0),
    14: (0.0, 1.05332e-04, 1.58967e-06, -3.03237e-08, 0.0),
    22: (0.0, 1.40156e-05, -8.74916e-07, 5.11227e-08, 0.0),
    23: (0.0, -3.98099e-05, -3.29639e-07, 1.94664e-09, 0.0),
}  # fmt: skip


def rows(d3, d11, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.664, 0.6, (1.94595, 17.98)),  # 1
        (20.0, 3.27, (1.816, 46.62)),
        (166.018, d3, None),
        (104.073, 0.7, (1.883, 40.76)),
        (6.802, 3.94, None),  # 5
        (-37.769, 0.6, (1.7432, 49.34)),
        (23.196, 0.81, None),
        (74.098, 1.02, (1.94595, 17.98)),
        (-167.781, 1.22, None),
        (38.32, 1.28, (1.94595, 17.98)),  # 10
        (354.031, d11, None),
        (0.0, 0.1, None),  # 12: stop
        (9.894, 2.26, (1.85135, 40.1)),
        (-705.214, 0.1, None),
        (23.438, 0.89, (1.618, 63.33)),  # 15
        (32.101, 0.1, None),
        (10.979, 1.16, (1.883, 40.76)),
        (15.689, 0.4, (1.8081, 22.76)),
        (6.338, 1.84, None),
        (-41.392, 0.4, (1.80518, 25.42)),  # 20
        (11.662, 2.5, (1.58313, 59.38)),
        (-11.523, d22, None),
        (10.213, 2.2, (1.497, 81.54)),
        (70.0, d24, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
