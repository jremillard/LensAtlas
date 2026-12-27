"""US8736977B2/embodiment-9: miniature camera lens, 5 elements, 3.28 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.28 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.209, None),  # 1: stop
    (1.14525, 0.479, (1.544, 55.9)),
    (-29.6972, 0.103, None),
    (-2.79364, 0.24, (1.64, 23.3)),
    (-100.0, 0.36, None),  # 5
    (-11.1002, 0.24, (1.64, 23.3)),
    (-100.0, 0.246, None),
    (-1.82054, 0.546, (1.544, 55.9)),
    (-0.73739, 0.283, None),
    (-3.5833, 0.28, (1.544, 55.9)),  # 10
    (1.22613, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.93396, 4.75955e-01, -5.52734e-01, 5.31029e-01, 1.34921e-01, -5.19251e-01, -3.31404e-01),
    3: (-50.0, -1.13858e-02, 1.47162e-01, -6.30653e-01, 1.64125e+00, -3.04364e+00, 2.22908e+00),
    4: (-42.0146, 9.59709e-04, 3.02862e-01, 4.02951e-01, -4.07372e+00, 7.91997e+00, -4.23425e+00),
    5: (-50.0, 2.10949e-01, -3.99521e-02, 5.57245e-01, -2.42337e+00, 2.84703e+00, 5.61982e-01),
    6: (-1.0, -4.33739e-01, -4.52642e-01, 1.09098e+00, -1.57296e+00, 3.66405e-01, 0.0),
    7: (-37.0633, -3.41635e-01, -1.62801e-01, 4.22017e-01, -2.58095e-01, 3.13407e-01, 0.0),
    8: (1.84974, 2.74821e-02, 2.06607e-01, -7.8783e-01, 1.50946e+00, -1.11427e+00, 2.86243e-01),
    9: (-3.49507, -2.05826e-01, 3.92158e-01, -4.30751e-01, 3.24794e-01, -1.19169e-01, 1.0328e-02),
    10: (-71.7395, -4.80816e-02, -5.07367e-02, 4.13341e-02, -5.09328e-03, -1.739e-03, 3.67782e-04),
    11: (-11.1823, -1.07449e-01, 4.0047e-02, -1.93749e-02, 6.94534e-03, -1.55669e-03, 1.63571e-04),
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
