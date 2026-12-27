"""US10838173B2/embodiment-6: miniature camera lens, 7 elements, 4.22 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.22 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.362, None),  # 1: stop
    (2.169, 0.533, (1.545, 56)),
    (19.514, 0.04, None),
    (2.061, 0.23, (1.648, 22)),
    (1.486, 0.395, None),  # 5
    (0.0, 0.104, None),
    (-48.674, 0.24, (1.544, 56)),
    (25.203, 0.055, None),
    (7.925, 0.891, (1.544, 56)),
    (-3.584, 0.132, None),  # 10
    (-1.341, 0.413, (1.664, 20.5)),
    (-2.198, 0.04, None),
    (1.455, 0.36, (1.544, 56)),
    (2.366, 0.638, None),
    (1.99, 0.375, (1.552, 49.3)),  # 15
    (1.185, 0.5, None),
    (0.0, 0.285, (1.517, 64.2)),
    (0.0, 0.41, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14554, 1.0181e-02, -1.3817e-02, 3.7921e-02, -5.0104e-02, 3.4299e-02, -9.3457e-03, 0.0),
    3: (90.0, -4.7692e-02, 1.7031e-01, -2.5741e-01, 2.0932e-01, -8.6158e-02, 1.2736e-02, 0.0),
    4: (-8.6339, -4.2445e-02, 1.4381e-01, -2.3485e-01, 2.028e-01, -9.0999e-02, 1.5341e-02, 0.0),
    5: (-3.4993, -7.4627e-03, 3.4565e-02, -8.0279e-03, -2.2941e-02, 2.4988e-02, -7.4871e-03, 0.0),
    7: (90.0, -6.1162e-02, 2.625e-02, -1.765e-02, 3.494e-02, -3.1021e-02, 8.7361e-03, 0.0),
    8: (90.0, -2.3871e-01, 1.1276e-01, 1.9325e-01, -2.5755e-01, 1.2415e-01, -2.2621e-02, 0.0),
    9: (-90.0, -1.9026e-01, 4.2644e-02, 2.512e-01, -2.948e-01, 1.3288e-01, -2.1864e-02, 0.0),
    10: (2.8995, -2.2136e-02, -1.6201e-01, 2.5026e-01, -1.6012e-01, 4.7111e-02, -5.1196e-03, 0.0),
    11: (-7.2594, -1.2156e-01, 2.3305e-02, 1.212e-01, -1.4095e-01, 7.3124e-02, -1.8365e-02, 1.7933e-03),
    12: (-0.33328, -6.4901e-02, 1.3013e-01, -8.9939e-02, 2.9761e-02, -1.5833e-03, -1.1174e-03, 1.6626e-04),
    13: (-8.2304, 8.5537e-02, -7.6512e-02, 1.7353e-02, -7.6782e-04, -8.1392e-04, 2.3978e-04, -2.0131e-05),
    14: (-1.8355, 6.3905e-02, -7.8717e-02, 2.9315e-02, -6.3269e-03, 8.4647e-04, -6.4951e-05, 2.1177e-06),
    15: (-14.767, -1.5883e-01, 4.1388e-02, -1.1451e-03, -1.1595e-03, 2.204e-04, -1.6674e-05, 4.7233e-07),
    16: (-5.3551, -1.1418e-01, 4.2549e-02, -1.1189e-02, 1.8503e-03, -1.7453e-04, 8.699e-06, -1.8192e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
