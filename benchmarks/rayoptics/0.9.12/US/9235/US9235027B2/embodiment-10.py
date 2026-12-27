"""US9235027B2/embodiment-10: miniature camera lens, 6 elements, 3.79 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.79 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.277, None),  # 1: stop
    (1.589, 0.495, (1.55, 56.5)),
    (15.292, 0.062, None),
    (2.621, 0.23, (1.64, 23.3)),
    (1.474, 0.355, None),  # 5
    (10.795, 0.715, (1.544, 55.9)),
    (-5.031, 0.242, None),
    (-1.085, 0.271, (1.64, 23.3)),
    (-1.539, 0.03, None),
    (2.281, 0.67, (1.535, 55.7)),  # 10
    (-97.719, 0.614, None),
    (-2.729, 0.32, (1.535, 55.7)),
    (4.685, 0.31, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.19, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.040469, 1.0984e-02, 1.8239e-02, -2.3862e-02, 5.0989e-02, -1.6604e-02, 2.3972e-03, -2.1914e-03),
    3: (-28.836, -4.669e-02, 2.2612e-01, -3.0115e-01, 2.0548e-01, -4.7578e-02, -1.7646e-02, -1.3689e-02),
    4: (-23.977, -4.2646e-02, 1.6875e-01, -1.8456e-01, 1.336e-02, 2.5968e-03, 2.8969e-02, -5.6179e-02),
    5: (-3.2364, -3.6942e-02, 1.8946e-01, -1.0378e-01, 1.7873e-03, -4.0393e-04, -1.1517e-02, 2.8884e-02),
    6: (-1.0, -6.078e-02, 3.6501e-02, -6.9126e-02, 7.0323e-02, -6.8708e-03, 2.494e-02, -2.0075e-02),
    7: (6.8775, -5.6584e-02, 5.1218e-02, -1.5544e-01, 2.3991e-01, -2.2834e-01, 1.2612e-01, -2.7294e-02),
    8: (-4.3219, 2.1593e-02, 1.7398e-02, 3.5607e-03, -4.1205e-03, 1.1504e-03, 1.0896e-03, -7.827e-04),
    9: (-0.94424, 8.7387e-02, -9.1194e-03, 1.9615e-02, -5.3739e-03, -7.7406e-04, 1.265e-04, 0.0),
    10: (-24.672, 2.0386e-02, -1.2516e-01, 1.129e-01, -6.2672e-02, 1.7552e-02, -2.3796e-03, 1.3325e-04),
    11: (-30.0, 6.6872e-02, -1.2942e-01, 8.7942e-02, -3.5543e-02, 8.6329e-03, -1.2172e-03, 7.8633e-05),
    12: (0.61317, -2.8767e-02, -6.6118e-02, 6.1606e-02, -2.1036e-02, 3.6656e-03, -3.1359e-04, 1.0723e-05),
    13: (0.20596, -8.7673e-02, -1.4839e-02, 2.5852e-02, -1.1063e-02, 2.2708e-03, -2.2617e-04, 8.6735e-06),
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
