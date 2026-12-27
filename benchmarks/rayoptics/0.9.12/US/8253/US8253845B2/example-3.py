"""US8253845B2/example-3: zoom lens, 9 elements, 5.31 to 25.03 mm, f/4.02 to 6.07. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19
    1: (5.31, 4.02, 0.3, 9.016, 4.115, 3.011, 0.000371),
    2: (11.53, 4.84, 5.757, 3.194, 4.74, 5.302, -0.000863),
    3: (25.03, 6.07, 11.551, 0.644, 10.923, 3.13, -0.003578),
}

ASPHERES = {  # surface: K, A3, A4, ... A14
    14: (-17.5127932, 6.13761685e-04, 1.49324058e-02, -2.09820853e-02, 1.17530957e-02, -7.28205247e-04, -2.71494274e-03, -2.37205117e-03, 1.93576934e-03, 8.62713918e-04, -2.45473505e-04, -4.97682684e-04, 1.79388663e-04),
    15: (-1.97751321, 7.11684812e-03, -2.1038566e-02, 4.26044348e-02, -3.97185672e-02, 1.11239388e-02, 4.92454546e-03, -2.56481402e-03, -4.09892994e-05, -3.63990306e-04, 1.01275876e-04, 1.62294655e-04, -5.38829476e-05),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.361, 0.65, (1.94595, 17.98)),  # 1
        (14.9, 2.37, (1.83481, 42.71)),
        (-76275.7647, d3, None),
        (211.3483, 0.54, (1.90366, 31.32)),
        (4.7637, 1.68, None),  # 5
        (0.0, 0.51, (1.834, 37.16)),
        (8.8409, 0.1, None),
        (6.7887, 2.04, (1.94595, 17.98)),
        (42.7101, d9, None),
        (0.0, 0.8, None),  # 10: stop
        (3.6076, 3.01, (1.58313, 59.38)),
        (-9.7956, 0.5, (1.92286, 18.9)),
        (534706488.798, 0.17, None),
        (5.0, 1.0, (1.50957, 56.38)),
        (3.0642, d15, None),  # 15
        (7.981, 1.85, (1.62041, 60.29)),
        (19.4303, d17, None),
        (0.0, 0.85, (1.5168, 64.2)),
        (0.0, d19, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
