"""US9291799B2/example-5: zoom lens, 9 elements, 3.42 to 9.73 mm, f/2.49 to 4.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d18
    1: (3.42, 2.49, 7.21, 1.86, 1.27),
    2: (5.71, 3.5, 4.09, 0.93, 5.32),
    3: (9.73, 4.76, 0.75, 2.5, 7.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.511, -1.22056e-03, 5.50708e-05, -8.77194e-06, 0.0),
    8: (-1.873, 1.62197e-03, 4.50251e-07, -1.60647e-05, 1.64748e-06),
    9: (-5.0, 2.86438e-04, -1.87756e-05, -1.15812e-05, 1.57748e-06),
    13: (0.0, 5.61945e-04, 2.8844e-04, 0.0, 0.0),
    14: (-5.0, 1.37995e-03, 4.52102e-04, 0.0, 0.0),
    16: (0.0, 8.4746e-03, -1.1498e-03, 0.0, 0.0),
    17: (0.0, 6.65787e-03, -7.04108e-04, 0.0, 0.0),
    19: (0.0, -4.18702e-03, 1e-04, 0.0, 0.0),
    20: (0.0, -3e-03, 4.9957e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.0, 0.4, (1.72271, 55.03)),  # 1
        (3.178, 1.23, None),
        (0.0, 4.7, (1.883, 40.8)),
        (0.0, 0.2, None),
        (8.682, 0.8, (1.94595, 17.98)),  # 5
        (12.664, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (4.298, 1.52, (1.62851, 59.17)),
        (-23.894, 0.5, None),
        (4.358, 1.06, (1.49739, 81.45)),  # 10
        (20.224, 0.4, (2.0013, 26.74)),
        (3.074, 0.3, None),
        (5.26, 1.25, (1.53367, 55.82)),
        (-11.101, d14, None),
        (306.869, 0.4, (1.53367, 55.82)),  # 15
        (3.817, 0.21, None),
        (4.974, 0.78, (1.63493, 23.9)),
        (9.063, d18, None),
        (11.027, 0.9, (1.53367, 55.82)),
        (-14.936, 0.3, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.7, None),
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
