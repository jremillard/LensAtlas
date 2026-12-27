"""US8654447B2/example-5: zoom lens, 11 elements, 5.13 to 27.71 mm, f/3.8 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d11, d14, d17, d20
    1: (5.13, 3.8, 0.6, 7.21, 13.71, 3.14, 1.93),
    2: (12.0, 4.6, 4.79, 3.02, 7.41, 5.3, 6.08),
    3: (27.71, 6.0, 7.3, 0.5, 1.44, 7.3, 10.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.67439e-05, 4.10716e-07, -7.43738e-09, -6.37897e-10),
    6: (0.0, 7.87668e-05, 8.34205e-07, -2.04326e-08, -1.97789e-10),
    7: (0.0, 6.39087e-04, 6.64459e-06, 8.5739e-08, 0.0),
    8: (0.0, -1.77657e-04, 6.69729e-06, 2.82839e-06, 0.0),
    12: (0.0, 7.99065e-04, -2.28138e-05, 1.39836e-05, -3.21881e-07),
    13: (0.0, 9.51938e-04, -7.71503e-06, 1.16142e-05, -8.07058e-08),
    15: (0.0, -1.89871e-04, 5.37175e-07, -7.5324e-08, 1.11305e-09),
    20: (0.0, 5.33973e-04, 2.31184e-05, -1.24374e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d17, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-74.688, 0.8, (2.00178, 19.32)),  # 1
        (18.062, 0.9, None),
        (0.0, 8.4, (1.90366, 31.31)),
        (0.0, 0.3, None),
        (13.524, 2.41, (1.85135, 40.1)),  # 5
        (-19.76, d6, None),
        (-11.691, 0.5, (1.864, 40.58)),
        (8.143, 0.94, None),
        (-26.513, 0.45, (1.883, 40.8)),
        (10.984, 1.07, (1.92286, 18.9)),  # 10
        (150.986, d11, None),
        (14.107, 1.06, (1.6779, 55.34)),
        (-24.947, 0.19, None),
        (0.0, d14, None),  # 14: stop
        (10.009, 2.8, (1.58913, 61.25)),  # 15
        (-9.42, 0.54, (1.84666, 23.78)),
        (-14.973, d17, None),
        (24.934, 0.5, (2.00069, 25.46)),
        (4.813, 1.98, (1.4971, 81.56)),
        (11.187, d20, None),  # 20
        (38.472, 2.4, (1.91082, 35.25)),
        (-14.89, 3.38, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 25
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
