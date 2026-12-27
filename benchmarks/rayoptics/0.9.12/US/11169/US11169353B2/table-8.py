"""US11169353B2/table-8: miniature camera lens, 7 elements, 3.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3769, None),  # 1: stop
    (1.6393, 0.4394, (1.55, 56.1)),
    (2.1276, 0.04, None),
    (2.5721, 0.6005, (1.55, 56.1)),
    (250.8481, 0.03, None),  # 5
    (4.4628, 0.24, (1.67, 20.4)),
    (2.7036, 0.4075, None),
    (-32.9235, 0.3428, (1.67, 20.4)),
    (-50.822, 0.1094, None),
    (-5.8593, 0.5039, (1.55, 56.1)),  # 10
    (-3.037, 0.0334, None),
    (4.0785, 0.324, (1.55, 56.1)),
    (5.5335, 0.2858, None),
    (1.5261, 0.3359, (1.54, 55.7)),
    (0.9364, 0.6707, None),  # 15
    (0.0, 0.11, (1.52, 64.2)),
    (0.0, 0.2266, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.5357, -8.56e-03, 7.249e-03, -3.993e-02, 3.7359e-02, -2.002e-02, 3.14e-05, 2.092e-03, 0.0),
    3: (-4.1273, 2.2676e-02, -3.805e-02, 3.596e-03, -1.531e-02, 9.995e-03, 0.0, 0.0, 0.0),
    5: (63.0, -8.016e-02, 2.686e-01, -4.1555e-01, 3.196e-01, -1.5156e-01, 4.7024e-02, -7.26e-03, 0.0),
    6: (-32.6523, -1.0877e-01, 2.704e-01, -4.1026e-01, 2.859e-01, -8.027e-02, 1.7689e-02, -4.42e-03, 0.0),
    7: (3.6541, -9.917e-02, -2.631e-02, 4.1103e-01, -1.1841e+00, 1.6614e+00, -1.1654e+00, 3.415e-01, 0.0),
    8: (63.0, -8.309e-02, -1.733e-02, -6.008e-02, 3.5458e-02, 0.0, 0.0, 0.0, 0.0),
    9: (51.2696, -1.0475e-01, 1.0834e-01, -1.1471e-01, 4.2201e-02, 0.0, 0.0, 0.0, 0.0),
    10: (-63.7406, -1.6415e-01, 3.3374e-01, -2.7623e-01, 1.1956e-01, -2.318e-02, 0.0, 0.0, 0.0),
    11: (-6.0068, -2.8115e-01, 5.6501e-01, -7.7447e-01, 7.242e-01, -4.0822e-01, 1.3312e-01, -2.3499e-02, 1.7545e-03),
    12: (-79.9, 1.1507e-01, -1.1478e-01, -7.311e-02, 1.3139e-01, -7.535e-02, 2.0254e-02, -2.1828e-03, 2.656e-05),
    13: (-5.6249, 1.3253e-01, -1.3895e-01, -6.43e-03, 6.4735e-02, -4.295e-02, 1.333e-02, -2.0171e-03, 1.1904e-04),
    14: (-9.2814, -4.3318e-01, 3.8761e-01, -2.5035e-01, 1.0563e-01, -2.675e-02, 3.892e-03, -2.9643e-04, 8.9304e-06),
    15: (-5.4675, -2.3326e-01, 1.6981e-01, -9.478e-02, 3.3207e-02, -6.45e-03, 5.82e-04, -7.903e-06, -1.3485e-06),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
