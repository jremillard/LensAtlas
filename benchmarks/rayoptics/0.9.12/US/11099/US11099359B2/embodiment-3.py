"""US11099359B2/embodiment-3: miniature camera lens, 5 elements, 3.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4067, None),  # 1: stop
    (1.6904, 0.8448, (1.546, 54.11)),
    (12.4234, 0.0898, None),
    (-26.7544, 0.2127, (1.666, 20.37)),
    (12.0681, 0.3663, None),  # 5
    (11.7109, 0.433, (1.666, 20.37)),
    (7.1554, 0.2343, None),
    (-4.0825, 0.5974, (1.546, 54.11)),
    (-1.5683, 0.0371, None),
    (0.0, 0.4833, (1.666, 20.37)),  # 10
    (0.0, 0.1748, None),
    (3.0788, 0.4, (1.546, 54.11)),
    (1.1838, 0.4819, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.4244, None),  # 15
    (0.0, -0.009762, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.894, 1.6346e-02, 1.0936e-02, -1.502e-02, -5.1233e-03, 2.4521e-02, -2.314e-02, 5.2838e-03, 2.3918e-04, 0.0),
    3: (-0.6, -9.3266e-02, 7.549e-02, -6.4383e-02, 8.7997e-02, -1.7008e-01, 1.6954e-01, -7.6728e-02, 1.2447e-02, 0.0),
    4: (-0.6, -1.1759e-01, 2.63e-01, -2.1556e-01, 1.3156e-01, -9.905e-02, 8.6391e-02, -2.8384e-02, 0.0, 0.0),
    5: (-59.3928, -5.8646e-02, 9.2662e-02, 6.7675e-01, -2.8974e+00, 5.8946e+00, -6.6935e+00, 4.0574e+00, -1.0161e+00, 0.0),
    6: (21.7994, -1.9773e-01, 3.5125e-01, -1.4727e+00, 3.3766e+00, -4.3698e+00, 2.9537e+00, -8.0921e-01, 0.0, 0.0),
    7: (-14.7928, -1.3907e-01, 2.0925e-01, -5.636e-01, 8.3674e-01, -7.1912e-01, 3.6134e-01, -9.53e-02, 9.7475e-03, 0.0),
    8: (0.3334, -8.0005e-02, 2.5711e-01, -3.9426e-01, 1.054e-01, 3.6545e-01, -4.3533e-01, 1.9754e-01, -3.3748e-02, 0.0),
    9: (-0.951, 1.3571e-01, -3.7883e-01, 5.1402e-01, -4.4602e-01, 2.5502e-01, -8.3808e-02, 1.3254e-02, -6.7707e-04, 0.0),
    10: (-6.0, 2.9741e-01, -6.7661e-01, 7.5803e-01, -6.1388e-01, 3.6084e-01, -1.5172e-01, 4.2569e-02, -6.8859e-03, 4.7227e-04),
    11: (-6.0, 3.2059e-01, -5.7244e-01, 5.086e-01, -3.0016e-01, 1.1982e-01, -3.1546e-02, 5.2028e-03, -4.8331e-04, 1.9167e-05),
    12: (-1.2436, -2.1557e-01, -4.3063e-02, 1.1888e-01, -6.2362e-02, 1.677e-02, -2.5984e-03, 2.3019e-04, -1.0493e-05, 1.766e-07),
    13: (-5.8173, -1.5822e-01, 6.2805e-02, -1.5821e-02, 4.6721e-03, -1.6648e-03, 4.1227e-04, -5.9205e-05, 4.5086e-06, -1.4147e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 12}  # number: front surface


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
