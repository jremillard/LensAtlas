"""US10126523B2/embodiment-1: zoom lens, 10 elements, 4.08 to 19.3 mm, f/3.6 to 5.18. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d11, d14, d17, d21
    1: (4.08, 3.6, 0.1, 3.95, 5.12, 2.18, 1.86),
    2: (8.85, 4.55, 2.76, 1.96, 2.38, 1.64, 4.47),
    3: (19.3, 5.18, 5.42, 0.11, 0.09, 0.5, 7.08),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.3192e-04, -1.86372e-06, 6.56316e-08),
    6: (0.0, 1.99857e-04, 0.0, 0.0),
    7: (0.0, 2.44291e-03, 0.0, 0.0),
    8: (0.0, 1.95529e-03, 2.55004e-04, 3.11313e-05),
    12: (0.0, -1.95797e-03, 2.72581e-05, 0.0),
    15: (0.0, -1.549e-03, -4.33859e-06, -4.46322e-06),
    21: (0.0, 3.00447e-03, 8.15257e-05, 1.7105e-05),
}  # fmt: skip


def rows(d6, d11, d14, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-99.892, 0.4, (2.00272, 19.3)),  # 1
        (18.713, 0.55, None),
        (0.0, 6.2, (1.91082, 35.3)),
        (0.0, 0.1, None),
        (8.054, 1.43, (1.76802, 49.2)),  # 5
        (-19.295, d6, None),
        (-170.899, 0.3, (1.85135, 40.1)),
        (5.226, 0.57, None),
        (-6.546, 0.3, (1.883, 40.8)),
        (7.134, 0.8, (1.95906, 17.5)),  # 10
        (-47.774, d11, None),
        (4.803, 0.83, (1.4971, 81.6)),
        (-42.872, 0.1, None),
        (0.0, d14, None),  # 14: stop
        (8.216, 2.5, (1.6779, 54.9)),  # 15
        (-3.924, 0.3, (1.95906, 17.5)),
        (-6.355, d17, None),
        (-8.928, 0.82, (1.89286, 20.4)),
        (-5.183, 0.51, None),
        (-6.099, 0.3, (1.9027, 31)),  # 20
        (11.099, d21, None),
        (0.0, 0.25, (1.51633, 64.1)),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
print(json.dumps(out))
