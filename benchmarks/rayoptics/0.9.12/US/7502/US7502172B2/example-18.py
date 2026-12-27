"""US7502172B2/example-18: zoom lens, 7 elements, 6.59 to 31.61 mm, f/2.94 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.59, 2.94, 18.44, 2.55, 2.96),
    2: (14.07, 4.69, 8.35, 10.04, 1.51),
    3: (31.61, 8.0, 1.17, 22.95, 2.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-7.211, -1.11916e-04, -2.65958e-06, 3.4323e-07, -6.14939e-09),
    2: (9.879, 6.85835e-05, -2.66199e-05, 1.55893e-06, -2.75621e-08),
    3: (-0.293, -5.00819e-04, -2.87026e-05, 1.61429e-06, 0.0),
    11: (-1.825, 1.73237e-04, -2.95462e-05, 1.14852e-06, -1.86965e-08),
    12: (10.769, -1.92977e-04, 9.27715e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-14.957, 0.9, (1.497, 81.54)),  # 1
        (27.924, d2, None),
        (5.876, 1.29, (1.8061, 40.92)),
        (-19.955, 0.01, (1.56384, 60.67)),
        (-19.955, 0.64, (1.48749, 70.23)),  # 5
        (-34.624, 0.1, None),
        (0.0, 0.2, None),  # 7: stop
        (12.534, 2.14, (1.92286, 18.9)),
        (3.811, d9, None),
        (-23.691, 2.36, (1.52542, 55.78)),  # 10
        (-5.644, d11, None),
        (-18.529, 1.0, (1.52542, 55.78)),
        (-29.667, 0.29, None),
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
