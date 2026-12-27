"""US9448385B2/embodiment-4: miniature camera lens, 6 elements, 4.2 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.2 / 2.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.32, None),  # 1: stop
    (1.764, 0.652, (1.572, 54.5)),
    (-217.526, 0.069, None),
    (-15.967, 0.24, (1.633, 23.4)),
    (4.515, 0.405, None),  # 5
    (12.096, 0.444, (1.607, 26.6)),
    (-23.625, 0.275, None),
    (-2.947, 0.818, (1.555, 55)),
    (-1.562, 0.05, None),
    (3.292, 0.349, (1.607, 26.6)),  # 10
    (1.719, 0.401, None),
    (3.33, 0.548, (1.555, 55)),
    (1.698, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.351, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.22999, -9.0977e-03, 3.2463e-02, -8.968e-02, 1.0722e-01, -5.9668e-02, 6.6019e-03, 0.0),
    3: (-10.0, -1.1197e-02, -6.4799e-02, 2.5323e-01, -3.6225e-01, 2.0672e-01, -4.2545e-02, 0.0),
    4: (3.0, -1.856e-02, -1.7301e-02, 2.7812e-01, -4.8153e-01, 3.3326e-01, -7.7692e-02, 0.0),
    5: (-7.1362, -7.9207e-04, 1.8083e-02, 8.495e-02, -1.4699e-01, 7.3024e-02, 1.6523e-02, 0.0),
    6: (-1.0, -1.3379e-01, 2.3793e-01, -1.0427e+00, 2.1699e+00, -2.6051e+00, 1.6304e+00, -3.9106e-01),
    7: (-1.0, -8.0079e-02, 1.2832e-01, -3.7413e-01, 5.385e-01, -4.5273e-01, 2.0713e-01, -3.6385e-02),
    8: (-3.1591, 3.9653e-03, 5.3956e-02, -4.0851e-02, 1.5224e-02, -1.9755e-03, -8.1107e-05, 0.0),
    9: (-1.9709, 1.708e-02, -9.3904e-03, 1.3557e-03, 1.8178e-02, -1.352e-02, 3.6934e-03, -3.6323e-04),
    10: (-3.8639, -1.0241e-01, 2.4761e-02, -1.0087e-02, 1.4849e-03, -1.1813e-04, 3.4229e-05, 0.0),
    11: (-7.387, -5.1948e-02, 3.6583e-03, 4.0538e-03, -3.3445e-03, 1.1221e-03, -1.6824e-04, 9.3141e-06),
    12: (-1.2293, -2.0811e-01, 8.7805e-02, -2.3752e-02, 4.8686e-03, -6.9359e-04, 5.7699e-05, -2.0571e-06),
    13: (-6.0952, -1.063e-01, 4.6673e-02, -1.6421e-02, 4.0564e-03, -6.1875e-04, 5.1247e-05, -1.7407e-06),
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
