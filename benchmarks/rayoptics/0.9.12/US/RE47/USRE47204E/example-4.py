"""USRE47204E/example-4: zoom lens, 7 elements, 4.7 to 27.01 mm, f/3.4 to 6.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.7, 3.4, 18.47, 3.84, 3.31),
    2: (10.51, 4.93, 6.37, 9.46, 3.77),
    3: (27.01, 6.52, 0.81, 27.33, 3.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.10813e-04, 1.52043e-06, 0.0, 0.0),
    4: (0.0, -3.7565e-04, 1.62042e-06, -1.43158e-08, -2.87193e-09),
    6: (0.0, -6.66112e-04, -2.17841e-05, 9.34287e-07, -7.54418e-08),
    7: (0.0, 3.58972e-04, -8.61359e-06, 0.0, 0.0),
    12: (0.0, 1.07879e-04, 2.97445e-06, 0.0, 0.0),
    13: (0.0, -2.10229e-03, 4.77762e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-107.388, 0.4, (1.72916, 54.68)),  # 1
        (6.785, 1.78, None),
        (11.904, 1.69, (1.63493, 23.9)),
        (27.575, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (5.467, 1.71, (1.58313, 59.38)),
        (-20.023, 0.12, None),
        (7.621, 1.35, (1.7725, 49.6)),
        (0.0, 0.4, (1.68893, 31.07)),
        (3.618, d10, None),  # 10
        (-55.556, 1.6, (1.53071, 55.69)),
        (-9.756, d12, None),
        (-56.0, 0.4, (1.53071, 55.69)),
        (-57.65, 0.3, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 15
        (0.0, 0.5, None),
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
