"""US7403341B2/data-14: zoom lens, 4 elements, 5.91 to 17.268 mm, f/3.26 to 5.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.91, 3.26, 11.08, 8.36),
    2: (11.87, 4.53, 3.78, 13.3),
    3: (17.268, 5.68, 1.51, 17.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.801, 7.68306e-04, -8.82529e-06, 2.19613e-06, -6.85302e-08, 0.0),
    6: (0.047, -5.30379e-04, 2.1854e-04, -7.99714e-05, 1.27635e-05, -7.63108e-07),
    8: (0.0, 3.00085e-03, 4.82212e-04, -1.36755e-04, 3.92413e-05, -3.28147e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (289.049, 1.24, (1.7432, 49.34)),  # 1
        (4.272, 1.35, None),
        (6.53, 1.67, (2.0033, 28.27)),
        (10.551, d4, None),
        (0.0, -0.5, None),  # 5
        (4.042, 3.55, (1.497, 81.61)),
        (-6.969, 1.11, (1.58393, 30.21)),
        (-75.231, d8, None),
        (0.0, 0.76, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 10
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.39, None),  # 12: stop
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
