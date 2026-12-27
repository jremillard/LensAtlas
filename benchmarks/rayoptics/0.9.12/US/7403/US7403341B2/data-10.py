"""US7403341B2/data-10: zoom lens, 4 elements, 5.62 to 16.279 mm, f/3.38 to 5.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.62, 3.38, 12.68, 7.83),
    2: (9.998, 4.32, 5.2, 11.24),
    3: (16.279, 5.69, 1.5, 16.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.024, 8.7924e-04, 1.70698e-06, 2.25859e-09, 1.19042e-08),
    6: (-0.033, -8.00844e-05, 2.50122e-06, 6.74718e-06, -7.28132e-07),
    8: (0.0, 3.04106e-03, 3.34496e-04, -2.4511e-05, 8.04457e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (922.031, 1.05, (1.8061, 40.92)),  # 1
        (4.095, 1.17, None),
        (6.921, 1.7, (2.00069, 25.46)),
        (17.3, d4, None),
        (0.0, -0.5, None),  # 5
        (3.828, 3.19, (1.497, 81.61)),
        (-6.086, 1.67, (1.68893, 31.07)),
        (-50.863, d8, None),
        (0.0, 0.76, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 10
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.6, None),  # 12: stop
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
