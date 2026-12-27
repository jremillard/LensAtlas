"""US8411370B2/embodiment-8: zoom lens, 12 elements, 4.8 to 85.49 mm, f/3.41 to 5.89. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d22
    1: (4.8, 3.41, 0.35, 18.462, 6.348, 4.628),
    2: (21.25, 4.69, 14.963, 5.192, 4.597, 13.68),
    3: (85.49, 5.89, 25.412, 0.45, 21.301, 4.276),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.94611e-04, -1.32866e-05, 1.36679e-07, -5.05058e-10),
    7: (0.0, 2.20409e-04, 3.96332e-06, 2.65125e-07, -1.43295e-08),
    10: (-2.55737, -1.28612e-04, 8.49045e-06, -2.36611e-07, 0.0),
    11: (0.0, -3.02933e-04, 2.38943e-06, -1.36738e-07, -1.98531e-11),
    15: (0.0, -6.78911e-04, -6.74477e-06, -1.31726e-06, 0.0),
    19: (0.0, -1.64076e-05, 4.08668e-05, -3.09774e-06, 0.0),
    20: (0.0, -1.25963e-05, 2.04565e-06, -1.06412e-07, 2.25025e-09),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.316, 0.9, (1.84666, 23.78)),  # 1
        (28.839, 4.548, (1.497, 81.608)),
        (-589.717, 0.15, None),
        (26.219, 3.078, (1.72916, 54.674)),
        (78.875, d5, None),  # 5
        (240.717, 0.3, (1.8208, 42.706)),
        (6.259, 3.049, None),
        (-18.546, 0.45, (1.755, 52.323)),
        (10.807, 0.25, None),
        (8.161, 1.863, (1.92286, 20.88)),  # 10
        (32.888, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (6.044, 1.602, (1.497, 81.608)),
        (1247.358, 1.654, None),
        (11.056, 1.648, (1.75501, 51.158)),  # 15
        (-12.969, 0.45, (1.8061, 33.269)),
        (7.988, 0.513, None),
        (-30.0, 1.0, (1.4971, 81.56)),
        (-12.834, d19, None),
        (15.233, 1.644, (1.72903, 54.041)),  # 20
        (-200.0, 0.4, (1.90366, 31.315)),
        (51.627, d22, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
