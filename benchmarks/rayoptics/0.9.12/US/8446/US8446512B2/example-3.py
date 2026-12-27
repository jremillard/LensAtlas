"""US8446512B2/example-3: zoom lens, 8 elements, 14.01 to 40.32 mm, f/3.99 to 6.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d12, d14
    1: (14.01, 3.99, 23.07, 1.98, 6.08),
    2: (29.41, 5.68, 6.35, 8.46, 12.03),
    3: (40.32, 6.83, 2.0, 13.01, 14.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 4.73945e-04, 3.09311e-06, 3.90756e-07, -4.0191e-09),
    14: (0.0, 3.31138e-05, -5.71483e-07, 3.0417e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.515, 1.0, (1.83481, 42.71)),  # 1
        (12.416, 4.38, None),
        (-314.149, 1.0, (1.6968, 55.53)),
        (25.508, 0.3, None),
        (17.363, 2.78, (1.84666, 23.78)),  # 5
        (43.521, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (7.758, 2.52, (1.8061, 40.92)),
        (33.63, 1.08, (1.7552, 27.51)),
        (6.041, 0.5, None),  # 10
        (7.004, 3.1, (1.51633, 64.14)),
        (132.249, d12, None),
        (218.112, 1.0, (1.52542, 55.78)),
        (15.042, d14, None),
        (109.239, 4.92, (1.51633, 64.14)),  # 15
        (-23.263, 12.64, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
