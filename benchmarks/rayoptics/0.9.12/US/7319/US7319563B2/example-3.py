"""US7319563B2/example-3: zoom lens, 6 elements, 5.96 to 17.34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d9, d11, d13; F/4 is assumed, no result depends on it
    1: (5.96, 4.0, 16.562, 3.23, 3.921, 0.633799),
    2: (10.05, 4.0, 6.242, 6.729, 4.102, 0.632447),
    3: (17.34, 4.0, 1.422, 15.4, 2.011, 0.610437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.00818, 2.47026e-04, 4.7018e-06, -1.25469e-07, 1.58935e-09, 0.0, 0.0),
    6: (-0.898118, 6.71516e-04, 4.5241e-05, -9.63004e-06, 5.83782e-07, 0.0, 0.0),
    9: (0.0, 3.06701e-03, 3.60221e-04, -2.91776e-05, 2.00545e-06, 0.0, 0.0),
    10: (0.0, -3.51348e-04, 2.95595e-05, -6.84761e-06, 6.66102e-07, -3.56669e-08, 7.75914e-10),
    11: (0.0, -1.06774e-04, -1.66481e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.5, 1.5, (1.80431, 40.9)),  # 1
        (5.807, 1.5, None),
        (9.487, 1.8, (1.84666, 23.8)),
        (27.52, d4, None),  # 4: stop
        (0.0, 0.9, None),  # 5
        (5.031, 2.35, (1.80431, 40.9)),
        (-5.088, 0.5, (1.69895, 30)),
        (3.876, 0.9, (1.60602, 57.4)),
        (5.41, d9, None),
        (24.154, 1.6, (1.66547, 55.2)),  # 10
        (-29.807, d11, None),
        (0.0, 2.04, (1.5168, 64.2)),
        (0.0, d13, None),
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
