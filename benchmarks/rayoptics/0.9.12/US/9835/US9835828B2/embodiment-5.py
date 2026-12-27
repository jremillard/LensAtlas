"""US9835828B2/embodiment-5: miniature camera lens, 5 elements, 2.872 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.872 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (245.986, 8.0, (1.617998, 63.3959)),  # 1
    (6.51036, 10.50164, None),
    (-16.4871, 3.704855, (1.632, 23.4)),
    (39.92855, 0.096415, None),
    (0.0, 0.103798, None),  # 5: stop
    (10.43694, 1.892628, (1.565, 58)),
    (-5.99334, 0.05, None),
    (3.92411, 3.000401, (1.565, 58)),
    (-5.70359, 0.135004, None),
    (-6.12175, 0.629304, (1.65, 21.4)),  # 10
    (4.84381, 0.7, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 2.1628, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (32.605077, -2.92608e-03, -1.17831e-05, 5.31561e-05, -8.44462e-06, 7.43485e-07, -5.21505e-12),
    4: (24.689602, -1.43322e-03, 2.7907e-04, 2.13513e-05, -2.9462e-06, -6.32108e-08, 1.64885e-08),
    6: (-17.845907, 3.24855e-03, -2.71009e-04, 2.78412e-05, -5.57617e-06, 1.2499e-11, -2.6671e-16),
    7: (-2.217866, -1.42451e-03, 1.79245e-05, -2.83657e-05, -4.03031e-07, 2.86041e-07, -4.12385e-08),
    8: (-0.503414, -1.03737e-03, 1.73682e-04, 3.99807e-06, -2.43309e-06, 2.64171e-07, 7.22658e-09),
    9: (-2.42648, -2.7225e-03, 1.69583e-03, -5.85812e-05, -7.80553e-05, 1.30969e-05, -5.48989e-07),
    10: (4.117109, 2.70682e-03, 6.32228e-04, -2.01844e-04, 1.28782e-05, -2.46793e-06, 5.79422e-07),
    11: (3.027811, 6.81434e-03, -1.83641e-03, 8.21925e-05, -2.25961e-05, 6.02923e-06, -1.11235e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
