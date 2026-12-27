"""US8736977B2/embodiment-8: miniature camera lens, 5 elements, 3.94 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.94 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (2.11459, 0.775, (1.53, 55.8)),
    (-18.4705, 0.316, None),
    (-4.0027, 0.371, (1.65, 21.4)),
    (-30.5064, 0.307, None),  # 5
    (-10.5783, 0.33, (1.544, 55.9)),
    (-19.0476, 0.318, None),
    (25.2653, 0.696, (1.535, 56.3)),
    (-1.47572, 0.18, None),
    (3.5462, 0.59, (1.535, 56.3)),  # 10
    (0.94953, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.38559, 2.75881e-02, -1.52247e-02, 1.52325e-02, -3.01233e-02, 0.0, 0.0, 0.0),
    3: (10.0078, -3.35895e-02, -6.83007e-02, 1.61947e-02, -3.89297e-02, 0.0, 0.0, 0.0),
    4: (-8.97184, -6.81388e-02, -8.54669e-02, -3.29511e-02, 0.0, 0.0, 0.0, 0.0),
    5: (1.0, 8.69627e-03, -4.40331e-02, -2.29306e-03, 0.0, 0.0, 0.0, 0.0),
    6: (1.0, -6.50242e-02, 6.57693e-02, -2.06067e-02, -1.13101e-03, 0.0, 0.0, 0.0),
    7: (-6.87739, -1.38034e-01, 5.81427e-02, -1.77377e-02, 8.26587e-03, 0.0, 0.0, 0.0),
    8: (1.0, 2.93604e-02, -1.10555e-01, 8.58585e-02, -3.89228e-02, 7.08577e-03, 0.0, 0.0),
    9: (-6.96211, -4.34242e-02, 1.20176e-02, 2.84748e-03, -8.81469e-03, 8.42903e-03, -3.02904e-03, 3.75179e-04),
    10: (-8.16193, -2.05892e-01, 6.14936e-02, -4.08816e-03, 8.38286e-04, -6.44025e-04, 8.42112e-05, 0.0),
    11: (-4.29501, -9.12595e-02, 3.32866e-02, -8.61477e-03, 1.3286e-03, -1.07984e-04, 3.07078e-06, 0.0),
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
