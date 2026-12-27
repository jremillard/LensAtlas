"""US9201216B2/embodiment-9: miniature camera lens, 6 elements, 3.06 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.06 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.04, None),  # 1: stop
    (3.139, 0.24, (1.65, 21.4)),
    (2.436, 0.114, None),
    (1.271, 0.384, (1.53, 55.8)),
    (1.567, 0.123, None),  # 5
    (2.308, 0.667, (1.544, 55.9)),
    (-3.069, 0.202, None),
    (-1.266, 0.4, (1.65, 21.4)),
    (-2.824, 0.183, None),
    (-11.571, 0.336, (1.544, 55.9)),  # 10
    (-5.165, 0.046, None),
    (1.353, 0.893, (1.535, 56.3)),
    (1.198, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.26, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-48.065, 7.0153e-02, -8.2562e-03, -4.3612e-01, 8.5472e-01, -5.8773e-01, 0.0, 0.0),
    3: (0.90894, -3.7741e-01, 9.6928e-01, -2.2098e+00, 2.6147e+00, -1.2616e+00, 0.0, 0.0),
    4: (0.035877, -4.1871e-01, 8.4618e-01, -1.6252e+00, 1.7756e+00, -1.105e+00, 2.7489e-01, 0.0),
    5: (0.90263, -2.6107e-01, 1.1096e-01, 2.1091e-01, -7.6661e-01, 6.4258e-01, -2.186e-01, 0.0),
    6: (2.3933, -1.4488e-01, -4.6178e-02, 1.3007e-01, -3.5857e-02, -2.1688e-01, 1.1916e-01, 0.0),
    7: (-9.9998, -7.1397e-02, -7.7573e-02, 1.2838e-01, -1.311e-01, -9.5546e-03, 3.8788e-02, 0.0),
    8: (-2.1754, -7.4036e-02, 5.1894e-02, 3.8089e-01, -8.4732e-01, 6.1184e-01, -1.4223e-01, 0.0),
    9: (-6.9654, -1.5896e-01, 2.9655e-01, -2.4334e-01, 1.1172e-01, -3.2955e-02, 7.6813e-03, 0.0),
    10: (2.9283, 3.128e-01, -2.9545e-01, 1.4464e-01, -3.5169e-02, -6.3347e-03, 3.3718e-03, 0.0),
    11: (-6.5975, 3.7231e-01, -3.898e-01, 2.9985e-01, -1.7164e-01, 6.0813e-02, -1.1469e-02, 8.7537e-04),
    12: (-2.1816, -1.5105e-01, 2.0192e-02, 1.4701e-02, -1.0079e-02, 2.668e-03, -1.2767e-04, -3.8629e-05),
    13: (-1.4122, -1.9639e-01, 1.0473e-01, -4.4293e-02, 1.2888e-02, -2.3993e-03, 2.5391e-04, -1.153e-05),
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
