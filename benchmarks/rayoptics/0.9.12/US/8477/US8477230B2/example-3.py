"""US8477230B2/example-3: zoom lens, 7 elements, 6.54 to 25.1 mm, f/2.74 to 6.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d3, d9, d11
    1: (6.54, 2.74, 14.1, 3.7, 3.26),
    2: (13.47, 4.06, 4.8, 9.81, 2.42),
    3: (25.1, 6.14, 0.3, 18.46, 2.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.317, 1.25939e-04, 3.7023e-07, 4.19316e-09, 0.0),
    2: (0.0, -4.19678e-04, 5.79213e-06, 4.62633e-08, 0.0),
    3: (0.701, -6.89254e-05, 2.00496e-06, 4.12169e-08, 5.4674e-11),
    4: (-0.088, -4.90879e-04, -2.10004e-05, 6.51579e-07, 3.12615e-09),
    5: (-3.208, 4.04069e-04, -3.29391e-05, 2.90967e-06, -8.9978e-08),
    11: (-0.831, 7.9627e-04, -2.33898e-05, 4.28033e-07, -3.24976e-09),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-12.787, 0.76, (1.52542, 55.78)),  # 1
        (11.152, 0.7, (1.63494, 23.22)),
        (24.628, d3, None),
        (6.036, 1.42, (1.7432, 49.34)),
        (-26.893, 0.11, None),  # 5
        (0.0, 0.08, None),  # 6: stop
        (12.034, 1.2, (1.8061, 40.92)),
        (-9.091, 0.97, (1.72151, 29.23)),
        (3.932, d9, None),
        (-20.0, 1.76, (1.52542, 55.78)),  # 10
        (-5.895, d11, None),
        (-10.0, 0.5, (1.52542, 55.78)),
        (-10.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 15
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
