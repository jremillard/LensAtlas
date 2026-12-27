"""USRE47204E/example-3: zoom lens, 7 elements, 4.72 to 27.31 mm, f/3.44 to 6.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.72, 3.44, 17.52, 3.8, 3.22),
    2: (11.0, 5.08, 5.41, 9.16, 4.23),
    3: (27.31, 6.72, 0.7, 26.9, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.14398e-04, 2.14045e-06, 0.0, 0.0),
    4: (0.0, -4.15289e-04, 7.39897e-06, -2.62628e-07, 0.0),
    6: (0.0, -8.06031e-04, -1.73341e-05, 3.1163e-07, -3.92018e-08),
    7: (0.0, 1.80835e-04, -1.0294e-05, 3.02081e-07, 0.0),
    12: (0.0, 1.30588e-04, 0.0, 0.0, 0.0),
    13: (0.0, -1.79123e-03, 3.08236e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-191.555, 0.5, (1.72916, 54.68)),  # 1
        (6.438, 1.77, None),
        (10.607, 1.71, (1.63493, 23.9)),
        (21.971, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (5.593, 1.63, (1.58313, 59.38)),
        (-18.379, 0.1, None),
        (6.991, 1.26, (1.8061, 40.92)),
        (63.116, 0.56, (1.74077, 27.79)),
        (3.586, d10, None),  # 10
        (-55.556, 1.65, (1.53071, 55.69)),
        (-10.515, d12, None),
        (-75.0, 0.4, (1.53071, 55.69)),
        (-31.555, 0.2, None),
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
