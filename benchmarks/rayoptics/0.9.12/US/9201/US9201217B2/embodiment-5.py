"""US9201217B2/embodiment-5: miniature camera lens, 5 elements, 3.33 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.33 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.3431, 0.51, (1.535, 55.7)),
    (37.1, 0.065, None),
    (-21.4947, 0.28, (1.633, 23.6)),
    (3.1377, 0.21, None),  # 5
    (5.1662, 0.39, (1.535, 55.7)),
    (24.8864, 0.42, None),
    (-6.1519, 0.68, (1.546, 55.9)),
    (-0.9092, 0.4, None),
    (-0.6065, 0.28, (1.535, 55.7)),  # 10
    (-2.968, 0.03, None),
    (0.0, 0.21, (1.517, 64)),
    (0.0, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.3221, 1.0457e-02, 1.5103e-02, -8.6607e-02, 1.1877e-01, -1.4852e-01, -2.1514e-01, 0.0, 0.0),
    3: (-38.7637, -1.1844e-01, 3.0807e-01, -6.8623e-01, 1.7475e-01, -5.8345e-01, 1.0141e+00, 0.0, 0.0),
    4: (-44.4437, -1.1362e-01, 5.4008e-01, -9.0229e-01, 1.0742e-01, 8.5155e-02, 7.2991e-01, 0.0, 0.0),
    5: (-54.1382, 1.2371e-01, 1.6679e-01, -3.2318e-01, 4.8461e-01, -4.0608e-01, 3.2814e-01, 0.0, 0.0),
    6: (-90.0, -1.9432e-01, 4.7648e-03, 3.1767e-01, -1.5328e+00, 2.3172e+00, -1.1325e+00, 0.0, 0.0),
    7: (90.0, -2.328e-01, 1.5003e-01, -2.1176e-01, -2.4079e-02, 1.8928e-01, -4.5146e-02, 0.0, 0.0),
    8: (17.1722, -2.8098e-01, 8.607e-02, 2.1992e-01, -2.5621e-01, -1.4822e-01, 3.6853e-01, -1.503961e-01, 0.0),
    9: (-0.9195, -1.3284e-03, 1.1439e-01, -5.9667e-02, 2.1597e-02, 7.5569e-04, -5.3271e-04, -8.901e-04, 0.0),
    10: (-1.9974, 3.1175e-01, -1.5972e-01, -8.8656e-02, 1.0295e-01, -5.0785e-03, -2.8295e-02, 1.2446e-02, -1.6435e-03),
    11: (-90.0, 1.8638e-01, -1.6682e-01, 6.1792e-02, -1.0605e-02, 1.1111e-04, 1.9228e-04, -1.6506e-05, -2.69e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
