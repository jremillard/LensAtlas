"""US7502172B2/example-2: zoom lens, 7 elements, 6.5 to 18.7 mm, f/3.3 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.5, 3.3, 13.21, 2.35, 2.29),
    2: (10.8, 4.3, 6.2, 6.06, 1.79),
    3: (18.7, 6.0, 1.21, 11.49, 2.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.0411, 6.7069e-04, -7.8503e-06, -1.83e-07, 3.4301e-09),
    2: (-3.2798, 5.0207e-04, 1.5198e-05, -1.1126e-06, 1.4226e-08),
    3: (-1.8486, 4.0743e-04, 6.9464e-05, -1.3137e-05, 0.0),
    11: (-1.1386, -3.2091e-04, -1.9734e-05, 5.8425e-07, 0.0),
    12: (-52.2476, 1.1369e-03, -1.1048e-04, 2.6042e-06, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.52, 0.9, (1.497, 81.54)),  # 1
        (65.93, d2, None),
        (5.67, 1.24, (1.8061, 40.92)),
        (-64.38, 0.1, None),
        (0.0, 0.16, None),  # 5: stop
        (7.27, 1.6, (1.8061, 40.92)),
        (-11.61, 0.01, (1.56384, 60.67)),
        (-11.61, 0.6, (1.80518, 25.42)),
        (3.13, d9, None),
        (-26.48, 1.96, (1.52542, 55.78)),  # 10
        (-7.95, d11, None),
        (12.66, 0.8, (1.52542, 55.78)),
        (87.29, 0.5, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.49, None),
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
