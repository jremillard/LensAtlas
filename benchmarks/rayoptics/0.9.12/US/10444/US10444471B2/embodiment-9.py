"""US10444471B2/embodiment-9: miniature camera lens, 7 elements, 5.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.9 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.797, None),  # 1: stop
    (1.693, 1.144, (1.518, 63.5)),
    (-7.597, 0.208, None),
    (-47.255, 0.16, (1.614, 26)),
    (2.869, 0.395, None),  # 5
    (-16.484, 0.335, (1.582, 30.2)),
    (-194.932, 0.305, None),
    (-7.04, 0.16, (1.639, 23.5)),
    (-7.991, 0.076, None),
    (52.892, 0.267, (1.669, 19.5)),  # 10
    (-30.341, 1.198, None),
    (0.0, 0.231, (1.511, 56.8)),
    (2.584, 0.209, None),
    (-203.252, 0.418, (1.669, 19.5)),
    (-18.029, 0.25, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.085, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20655, 9.0627e-04, 4.1231e-03, -3.8051e-03, 2.299e-03, -4.637e-04, 0.0, 0.0),
    3: (-51.216, 6.0717e-03, 2.8119e-02, -3.2431e-02, 1.8361e-02, -5.7022e-03, 7.6152e-04, 0.0),
    4: (90.0, -1.2975e-01, 3.7254e-01, -4.1725e-01, 2.5679e-01, -8.5998e-02, 1.242e-02, 0.0),
    5: (-11.923, -1.0451e-01, 3.8708e-01, -3.3534e-01, 1.7516e-01, -3.1904e-02, 0.0, 0.0),
    6: (78.783, -2.5761e-02, 1.294e-01, -3.9405e-03, -3.548e-02, 1.8943e-02, 2.4793e-04, 0.0),
    7: (-90.0, -2.6961e-02, 3.171e-02, 4.5403e-02, -7.9923e-02, 3.4569e-02, -1.968e-03, 0.0),
    8: (22.947, -2.8298e-02, -2.946e-01, 5.3811e-01, -6.9435e-01, 4.8062e-01, -1.3178e-01, 0.0),
    9: (-15.029, 3.9245e-02, -1.4466e-01, 3.5274e-01, -4.5334e-01, 2.9114e-01, -7.0313e-02, 0.0),
    10: (90.0, -4.816e-02, 1.2037e-01, -4.2596e-02, -3.3463e-02, 2.9253e-02, -5.8908e-03, 0.0),
    11: (8.8132, -7.2722e-02, 6.7858e-02, -4.3196e-02, 4.9167e-02, -3.134e-02, 7.5795e-03, 0.0),
    12: (-36.735, -1.458e-01, -6.1088e-02, 1.6256e-01, -1.1708e-01, 4.0165e-02, -6.4712e-03, 3.8825e-04),
    13: (-2.3425, -1.601e-01, 4.0189e-02, 1.6555e-02, -2.1999e-02, 9.0453e-03, -1.7797e-03, 1.4181e-04),
    14: (-90.0, -1.6022e-01, 2.1321e-01, -1.7035e-01, 7.1405e-02, -1.5484e-02, 1.5851e-03, -5.4648e-05),
    15: (-43.069, -2.1992e-01, 2.2302e-01, -1.2488e-01, 3.3137e-02, -2.6981e-03, -3.623e-04, 5.654e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
