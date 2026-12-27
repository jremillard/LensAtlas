"""US9354426B2/embodiment-8: miniature camera lens, 6 elements, 2.98 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.98 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.069, None),  # 1: stop
    (1.995, 0.314, (1.535, 56.3)),
    (2.111, 0.086, None),
    (1.545, 0.291, (1.535, 56.3)),
    (2.367, 0.187, None),  # 5
    (4.412, 0.53, (1.535, 56.3)),
    (-3.565, 0.254, None),
    (-0.749, 0.339, (1.65, 21.4)),
    (-1.44, 0.035, None),
    (2.419, 0.944, (1.535, 56.3)),  # 10
    (-0.851, 0.117, None),
    (0.0, 0.288, (1.535, 56.3)),
    (0.692, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.317, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.3872, -1.908e-02, 2.804e-01, -9.4735e-01, 6.6878e-01, 2.0138e+00, -3.6224e+00),
    3: (-20.0, -1.402e-01, 1.2134e-01, -7.1546e-02, -1.3245e+00, 9.3684e-01, -3.4626e-01),
    4: (-7.0403, -2.7603e-01, 4.7847e-01, -1.215e+00, 8.9715e-01, -1.1319e-01, -1.9154e+00),
    5: (-2.8509, -2.851e-01, 1.9989e-01, -2.4674e-01, 1.4256e-01, -2.6736e-01, 1.5059e-01),
    6: (-20.0, -1.7987e-01, -8.8145e-02, 1.0272e-01, -1.0705e-01, -9.8516e-02, 1.587e-01),
    7: (5.4921, -5.6842e-02, -1.8252e-01, 5.3588e-02, 1.2928e-02, 3.9173e-03, 2.2232e-03),
    8: (-1.8084, 3.5026e-01, -8.8762e-01, 1.1341e+00, -9.2008e-01, 5.8851e-01, -1.9669e-01),
    9: (-2.4885, 1.4882e-01, -2.7313e-01, 3.2233e-01, -2.494e-01, 1.2865e-01, -2.9165e-02),
    10: (-5.0536, -1.693e-01, 1.6262e-01, -9.3225e-02, 1.4915e-02, 9.5168e-04, 2.014e-04),
    11: (-6.2338, -2.2263e-02, -2.9637e-02, 1.0177e-01, -8.4146e-02, 2.6664e-02, -2.7546e-03),
    12: (-1.0, -1.3658e-01, 3.7702e-02, -6.7813e-03, -1.1484e-03, 6.1364e-04, 8.7446e-06),
    13: (-5.6909, -7.3282e-02, 2.1195e-02, -5.9747e-03, 1.0568e-03, -9.2687e-05, 1.9503e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
