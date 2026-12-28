"""US8218242B2/example-2: zoom lens, 9 elements, 6.18 to 23.3 mm, f/2.79 to 6.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d17, d19
    1: (6.18, 2.79, 20.5184, 4.0172, 5.2351, 1.130368),
    2: (12.0, 3.98, 8.8276, 13.6062, 3.5878, 1.100631),
    3: (23.3, 6.13, 2.1085, 27.9646, 2.2742, 1.106694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 9e-05, -1e-07, 0.0, 0.0),
    2: (-0.0904, 7.2878e-05, 1.4518e-06, 0.0, 1.7916e-10),
    10: (0.0, -4.7969e-05, 0.0, -7.4668e-08, 0.0),
    13: (0.0, -5.0112e-04, -1.4933e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.0, 1.8, (1.8061, 40.77)),  # 1
        (8.1016, 4.9, None),
        (-100.137, 0.9, (1.72916, 54.66)),
        (28.0041, 0.2, None),
        (15.2655, 2.2, (1.808095, 22.76)),  # 5
        (69.4671, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (9.7056, 1.7, (1.49782, 82.52)),
        (170.1195, 0.2, None),
        (5.9598, 2.1, (1.6935, 53.22)),  # 10
        (36.256, 0.7, (1.68893, 31.16)),
        (4.5687, 1.2, None),
        (23.7051, 1.5, (1.49589, 82.24)),
        (369.7372, d14, None),
        (30.2543, 2.4, (1.603, 65.47)),  # 15
        (-17.5786, 0.8, (1.80518, 25.43)),
        (-28.2877, d17, None),
        (0.0, 1.0, (1.51633, 64.14)),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
