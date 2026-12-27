"""US10215962B2/embodiment-4: miniature camera lens, 6 elements, 1.4 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.4 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.463, 0.8, (1.545, 56)),  # 1
    (0.815, 2.374, None),
    (-26.833, 0.749, (1.66, 20.4)),
    (-5.89, 0.05, None),
    (0.0, 0.204, None),  # 5
    (-3.303, 1.5, (1.639, 23.3)),
    (-2.243, -0.006, None),
    (0.0, 0.356, None),  # 8: stop
    (5.201, 1.432, (1.544, 55.9)),
    (-1.535, 0.035, None),  # 10
    (-1.266, 0.62, (1.66, 20.4)),
    (25.046, 0.15, None),
    (2.157, 2.176, (1.544, 55.9)),
    (-3.797, 1.246, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.8736, -4.7146e-03, 3.3907e-04, -9.5116e-06, 1.0422e-07, 0.0, 0.0, 0.0),
    2: (-0.91801, -2.6488e-02, 3.2562e-02, -6.7394e-03, 0.0, 0.0, 0.0, 0.0),
    3: (89.596, -1.2658e-02, -8.5867e-03, -7.3992e-03, 7.6975e-03, -1.5071e-03, -5.2374e-06, 0.0),
    4: (8.3391, 2.45e-02, -3.4147e-02, 4.3018e-02, -2.6934e-02, 1.1437e-02, -7.1921e-04, 0.0),
    6: (-26.244, -6.4706e-02, 5.3289e-02, -4.1596e-02, 2.2502e-02, -4.7925e-03, 0.0, 0.0),
    7: (-10.475, -1.2246e-01, 9.0189e-02, -6.7992e-02, 3.4367e-02, -8.3083e-03, 0.0, 0.0),
    9: (-90.0, 4.0963e-02, -9.8558e-02, 1.2436e-01, -9.4363e-02, 2.6383e-02, 0.0, 0.0),
    10: (-0.40604, -2.1903e-01, 4.2002e-01, -3.4762e-01, 1.4409e-01, -3.1877e-02, 3.5383e-03, 0.0),
    11: (-1.4078, -4.0417e-02, 1.2412e-01, -6.7173e-02, -3.3424e-02, 3.2562e-02, -6.0734e-03, 0.0),
    12: (-0.44458, 8.1279e-02, -9.2612e-02, 6.5745e-02, -3.2902e-02, 1.0154e-02, -1.7104e-03, 1.2069e-04),
    13: (-8.1556, 5.3096e-03, -4.7938e-03, 4.7e-03, -2.0868e-03, 4.8696e-04, -5.9052e-05, 2.9494e-06),
    14: (-10.187, -5.1215e-02, 2.2508e-02, -7.7098e-03, 2.2049e-03, -3.6718e-04, 2.9234e-05, -8.2311e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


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
