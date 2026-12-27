"""US8094382B2/table-25: zoom lens, 7 elements, 5 to 19.41 mm, f/2.7 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 14.973, 3.034, 3.794, 0.590751),
    2: (9.62, 3.7, 5.555, 7.917, 3.715, 0.592306),
    3: (19.41, 6.0, 0.969, 18.989, 1.823, 0.595857),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.948e-03, -6.276e-05, 7.502e-07),
    4: (0.0, 1.68e-03, -2.414e-05, -1.921e-06),
    5: (0.0, -7.892e-04, 4.118e-05, -1.602e-06),
    6: (0.0, -9.165e-04, 7.586e-06, 3.065e-07),
    10: (0.0, 3.573e-03, -4.299e-05, -1.717e-05),
    11: (0.0, 7.537e-03, 2.24e-04, -5.621e-06),
    12: (0.0, -4.639e-05, -9.596e-06, -8.985e-07),
    13: (0.0, 2.784e-04, -2.713e-05, -3.906e-07),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.618, 0.7, (1.618, 63.4)),  # 1: stop
        (5.563, 1.804, None),
        (12.0, 1.0, (1.54358, 55.7)),
        (8.016, 0.388, None),
        (7.295, 2.0, (1.60641, 27.2)),  # 5
        (13.624, d6, None),
        (5.103, 1.9, (1.883, 40.8)),
        (-10.734, 0.5, (1.84666, 23.8)),
        (15.048, 0.4, None),
        (200.0, 0.9, (1.60641, 27.2)),  # 10
        (11.145, d11, None),
        (49.55, 1.8, (1.54358, 55.7)),
        (-15.075, d13, None),
        (0.0, 0.35, (1.51633, 64.1)),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d17, None),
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
