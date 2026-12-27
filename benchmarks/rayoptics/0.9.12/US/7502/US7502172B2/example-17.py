"""US7502172B2/example-17: zoom lens, 7 elements, 6.52 to 25.07 mm, f/3.04 to 7.09. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.52, 3.04, 16.37, 2.29, 2.8),
    2: (12.55, 4.5, 7.85, 8.5, 1.76),
    3: (25.07, 7.09, 1.56, 18.07, 2.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-12.994, -1.6233e-04, -5.98347e-06, 3.89382e-07, -3.89826e-09),
    2: (-1.612, -1.80218e-05, -1.19773e-05, 4.95776e-07, 2.1034e-11),
    3: (-0.289, -6.38433e-04, -2.17034e-05, 4.50188e-07, 0.0),
    11: (-4.538, -6.52811e-04, 9.29476e-06, 2.09845e-07, -9.20293e-09),
    12: (1032.803, -1.37679e-03, 6.16885e-05, -4.02989e-07, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-19.181, 0.92, (1.52542, 55.78)),  # 1
        (21.906, d2, None),
        (6.268, 1.63, (1.8061, 40.92)),
        (-9.628, 0.01, (1.56384, 60.67)),
        (-9.628, 1.28, (1.48749, 70.23)),  # 5
        (-36.586, 0.1, None),
        (0.0, 0.2, None),  # 7: stop
        (15.142, 1.59, (1.92286, 18.9)),
        (4.115, d9, None),
        (-57.058, 2.63, (1.6935, 53.21)),  # 10
        (-7.792, d11, None),
        (-133.522, 1.0, (1.52542, 55.78)),
        (154.287, 0.16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.2, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
