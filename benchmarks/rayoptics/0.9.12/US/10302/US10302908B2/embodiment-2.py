"""US10302908B2/embodiment-2: miniature camera lens, 6 elements, 3.101 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.101 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.80286, 1.988679, (1.8045, 39.63)),  # 1
    (11.43829, 6.048527, None),
    (76.0043, 1.9286, (1.565, 58)),
    (8.46455, 5.319763, None),
    (86.57026, 3.646821, (1.65, 21.4)),  # 5
    (-17.262, 11.75559, None),
    (0.0, 0.694658, None),  # 7: stop
    (127.5429, 0.788509, (1.565, 58)),
    (-16.3582, 0.173697, None),
    (7.06044, 5.972578, (1.565, 58)),  # 10
    (-6.70081, 1.029757, None),
    (-6.9874, 4.302377, (1.65, 21.4)),
    (28.62932, 0.5, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.000456, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (16.916884, 1.18668e-05, -1.66324e-07, -1.53973e-09, 1.46657e-12),
    4: (-0.157674, -7.7719e-05, -8.73694e-07, 1.62204e-10, 9.56416e-11),
    5: (50.0, 6.05646e-05, 4.82786e-07, 6.20898e-10, 2.05212e-11),
    6: (-5.352492, 2.8367e-05, 1.44941e-07, 6.33469e-10, -7.56361e-11),
    8: (50.0, 1.4891e-04, -2.21294e-05, -2.1556e-06, -1.54881e-07),
    9: (-2.756971, -2.98142e-05, -2.03518e-05, -1.84963e-06, -8.61308e-08),
    10: (-0.668221, -2.79338e-04, -5.19148e-06, -1.00706e-07, -9.38025e-09),
    11: (0.194461, 1.47568e-04, 1.09271e-05, -2.01085e-07, 1.07574e-08),
    12: (1.006557, -1.2989e-03, 9.91485e-05, -1.93065e-06, 1.39809e-07),
    13: (44.17376, 1.5333e-04, -8.09421e-05, -3.91415e-06, 1.27261e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
