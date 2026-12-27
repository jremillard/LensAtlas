"""US8477230B2/example-2: zoom lens, 6 elements, 6.27 to 30.4 mm, f/2.45 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d3, d9, d11
    1: (6.27, 2.45, 14.91, 2.16, 2.94),
    2: (13.6, 3.84, 5.36, 8.92, 2.0),
    3: (30.4, 6.83, 0.3, 20.68, 0.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-5.139, 1.16427e-04, -1.2894e-06, 0.0),
    3: (0.0, 3.36449e-04, -1.77161e-06, 0.0),
    5: (-1.51, 5.19673e-04, 3.42006e-05, -3.21256e-06),
    6: (0.0, 2.23013e-03, -9.84966e-05, 1.17518e-06),
    9: (-0.745, -1.35331e-03, 3.34481e-04, 2.58848e-06),
    11: (-0.745, 1.15198e-03, -2.92821e-05, 3.79516e-07),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.946, 0.7, (1.52542, 55.78)),  # 1
        (10.738, 0.76, (1.63494, 23.22)),
        (40.183, d3, None),
        (0.0, -0.2, None),  # 4: stop
        (5.417, 1.57, (1.7432, 49.34)),  # 5
        (-11.069, 0.1, None),
        (15.682, 1.0, (1.92286, 18.9)),
        (5.695, 1.53, (1.6935, 53.21)),
        (3.162, d9, None),
        (-61.542, 2.49, (1.52542, 55.78)),  # 10
        (-6.128, d11, None),
        (0.0, 0.6, (1.52542, 55.78)),
        (0.0, 0.3, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 15
        (0.0, -0.01, None),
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
