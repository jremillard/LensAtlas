"""US8941933B2/embodiment-2: miniature camera lens, 4 elements, 1.48 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.48 / 2.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (0.597, 0.283, (1.544, 55.9)),
    (3.534, 0.171, None),
    (-1.159, 0.19, (1.64, 23.3)),
    (5.466, 0.062, None),  # 5
    (3.917, 0.239, (1.535, 55.7)),
    (-0.666, 0.025, None),
    (0.942, 0.226, (1.535, 55.7)),
    (0.401, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.34256, -3.8114e-01, -2.2388e+00, 4.682e+01, -4.5015e+02, 0.0, 0.0, 0.0),
    3: (90.0, -6.3349e-01, -2.1567e+01, 2.7841e+02, -1.8784e+03, 0.0, 0.0, 0.0),
    4: (-90.0, -1.2924e+01, 2.0911e+02, -2.7391e+03, 2.1348e+04, -7.1686e+04, 0.0, 0.0),
    5: (-90.0, -5.976e+00, 3.397e+01, -1.7623e+02, 1.0544e+03, -2.072e+03, 0.0, 0.0),
    6: (-5.838, 3.1378e+00, -1.1159e+02, 1.8257e+03, -1.8688e+04, 1.1079e+05, -3.5079e+05, 4.5668e+05),
    7: (-9.9597, -1.8084e-01, 2.8146e+01, -1.8994e+02, 5.2156e+02, -6.9132e+02, 4.1833e+02, -9.2117e+01),
    8: (-0.96381, -6.6654e+00, 3.4975e+01, -8.1216e+01, 4.4393e+01, 1.0699e+02, -1.2785e+02, 8.2709e+00),
    9: (-5.2976, -3.3552e+00, 1.5657e+01, -5.3915e+01, 1.285e+02, -1.9526e+02, 1.6196e+02, -5.3997e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
