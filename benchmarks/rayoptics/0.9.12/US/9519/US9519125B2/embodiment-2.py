"""US9519125B2/embodiment-2: zoom lens, 9 elements, 4.45 to 43.64 mm, f/3.23 to 6.57. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d9, d14, d16
    1: (4.45, 3.23, 0.73, 13.79, 3.39, 3.65),
    2: (15.65, 5.37, 8.58, 4.91, 11.73, 2.82),
    3: (43.64, 6.57, 17.62, 0.5, 15.99, 2.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (19.5008, -1.73827e-03, 8.16525e-05, -2.49837e-06, 3.60277e-08),
    7: (1.2216, -2.17378e-03, 1.01474e-04, -3.87181e-06, 6.07659e-08),
    10: (-0.62128, -3.28639e-04, -1.0508e-05, 4.41536e-06, 0.0),
    11: (-10.32713, 1.05232e-04, 1.67796e-05, -5.97666e-07, 6.53692e-07),
    15: (1.65065, 1.16771e-03, -1.23913e-04, 5.50787e-06, -1.09753e-07),
    16: (-2.964988, 1.543685e-03, -1.6708e-04, 6.70901e-06, -1.1873e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.254, 0.68, (2.001, 29.13)),  # 1: stop
        (12.097, 3.28, (1.6968, 55.46)),
        (281.268, d3, None),
        (-89.788, 0.5, (1.8061, 40.73)),
        (5.42, 1.98, None),  # 5
        (21.71, 0.7, (1.5312, 56.51)),
        (8.348, 0.1, None),
        (7.784, 1.25, (2.1042, 17.02)),
        (11.939, d9, None),
        (5.096, 2.0, (1.5892, 60.62)),  # 10
        (-13.511, 0.14, None),
        (6.605, 1.2, (1.8061, 33.27)),
        (-20.703, 0.36, (1.8052, 25.46)),
        (3.5, d14, None),
        (33.894, 1.7, (1.5312, 56.51)),  # 15
        (-13.774, d16, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.53, None),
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
