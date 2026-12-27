"""US8928993B2/example-5: zoom lens, 9 elements, 5.04 to 24.45 mm, f/2.04 to 3.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d16, d18
    1: (5.04, 2.04, 0.3, 22.73, 4.18, 2.8),
    2: (10.88, 2.47, 5.8, 7.74, 4.99, 6.12),
    3: (24.45, 3.11, 16.48, 1.45, 10.33, 7.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.99939e-05, -7.31309e-07, 0.0),
    6: (0.0, 8.66142e-05, -1.3766e-06, 0.0),
    10: (0.0, -1.61669e-04, -1.88985e-06, -3.85013e-08),
    11: (0.0, 2.30075e-05, -3.97947e-07, 0.0),
    16: (0.0, 2.17691e-04, 7.02441e-06, -3.73778e-07),
    17: (0.0, -1.14736e-04, 4.29259e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.558, 2.52, (1.437, 95.1)),  # 1
        (-350.0, d2, None),
        (227.639, 0.5, (1.883, 40.76)),
        (7.929, 3.69, None),
        (-28.111, 0.5, (1.883, 40.76)),  # 5
        (42.109, 0.2, None),
        (18.962, 1.7, (1.92286, 20.88)),
        (-110.652, d8, None),
        (0.0, 0.1, None),  # 9: stop
        (7.986, 2.0, (1.7432, 49.34)),  # 10
        (-688.203, 0.1, None),
        (8.665, 2.1, (1.883, 40.76)),
        (103.576, 0.4, (1.84666, 23.78)),
        (4.659, 2.2, None),
        (7.0, 1.1, (1.497, 81.61)),  # 15
        (8.673, d16, None),
        (10.874, 1.8, (1.52542, 55.78)),
        (138.834, d18, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
