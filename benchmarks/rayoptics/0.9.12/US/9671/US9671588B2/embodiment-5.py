"""US9671588B2/embodiment-5: miniature camera lens, 6 elements, 4.13 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.13 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.255, None),  # 1: stop
    (1.5, 0.3, (1.544, 55.9)),
    (1.371, 0.151, None),
    (1.865, 0.612, (1.544, 55.9)),
    (-3.576, 0.05, None),  # 5
    (-8.368, 0.265, (1.639, 23.5)),
    (3.231, 0.426, None),
    (2.892, 0.319, (1.639, 23.5)),
    (3.308, 0.45, None),
    (-1.768, 0.565, (1.544, 55.9)),  # 10
    (-0.784, 0.05, None),
    (5.648, 0.445, (1.544, 55.9)),
    (0.942, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.457, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.55896, -4.7192e-02, 1.3599e-02, -1.8138e-02, -1.7872e-02, 0.0, 0.0),
    3: (-1.4494, -7.0688e-02, 6.7547e-02, -9.4969e-02, 0.0, 0.0, 0.0),
    4: (-6.3163, 3.9453e-02, -4.779e-02, -1.5747e-02, 2.6867e-03, 0.0, 0.0),
    5: (-56.354, -2.057e-02, -1.9058e-01, 2.3811e-01, -9.1459e-02, 0.0, 0.0),
    6: (-43.569, 1.8352e-01, -4.1269e-01, 5.0227e-01, -2.4357e-01, 2.7318e-02, 0.0),
    7: (5.3797, 3.33e-02, -7.7319e-02, 8.0864e-02, -3.4197e-02, 3.8233e-04, 0.0),
    8: (-9.0249, -9.809e-02, 3.2554e-02, -3.1922e-02, -3.2857e-02, 1.7673e-02, 0.0),
    9: (-18.336, -1.0549e-01, 5.8699e-02, -5.4107e-02, 4.0901e-03, 7.7777e-03, -1.352e-03),
    10: (-3.9819, -2.6887e-01, 1.3592e-01, 1.9802e-01, -2.267e-01, 8.5227e-02, -1.1376e-02),
    11: (-3.0957, -1.1386e-01, -9.7432e-02, 3.0547e-01, -2.0319e-01, 5.6128e-02, -5.7523e-03),
    12: (1.9367, -5.3755e-02, 2.7217e-02, -1.1348e-02, 2.15e-03, -1.5555e-04, 2.0108e-06),
    13: (-6.9866, -6.2835e-02, 2.6537e-02, -8.0041e-03, 1.3291e-03, -1.2193e-04, 5.0552e-06),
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
