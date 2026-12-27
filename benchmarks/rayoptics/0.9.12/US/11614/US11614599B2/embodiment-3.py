"""US11614599B2/embodiment-3: miniature camera lens, 4 elements, 1.321 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.321 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (0.622944458, 0.256, (1.535, 56.27)),
    (4.031994408, 0.029, None),
    (0.0, 0.136, None),
    (-0.924041418, 0.259, (1.535, 56.27)),  # 5
    (-0.354752433, 0.05, None),
    (-0.245490266, 0.17, (1.642, 22.46)),
    (-0.418477027, 0.025, None),
    (0.505054153, 0.17, (1.642, 22.46)),
    (0.39450852, 0.165, None),  # 10
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.85921, 5.599856e+00, -6.372193e+01, 8.804139e+02, -1.027121e+04, 8.147728e+04, -3.756482e+05, 7.102846e+05),
    3: (-0.2548739, -7.247753e-01, 7.51125e+00, -2.827608e+02, 2.944985e+03, -1.379222e+04, -3.982158e+04, 3.582618e+05),
    5: (-25.75272, -6.021683e+00, 3.594659e+01, -4.507293e+02, 4.614342e+03, -3.469052e+04, 1.008579e+05, -2.484966e+04),
    6: (-1.792746, 3.558782e+00, 2.173699e+00, -2.187654e+03, 4.3149e+04, -3.669063e+05, 1.448955e+06, -2.190597e+06),
    7: (-3.1715, 6.155732e+00, -1.169016e+02, -5.718201e+02, 3.154356e+04, -3.159463e+05, 1.326918e+06, -2.116712e+06),
    8: (-0.7701317, 5.661774e+00, -7.024593e+01, 1.149627e+02, 4.615139e+03, -3.836392e+04, 1.210188e+05, -1.376613e+05),
    9: (-16.15665, 9.405843e-02, -1.207976e+02, 1.314207e+03, -6.850492e+03, 1.948933e+04, -2.938333e+04, 1.884324e+04),
    10: (-4.031948, -5.707877e+00, 2.241881e+01, -4.354937e+01, -5.439969e+00, 1.811404e+02, -3.140455e+02, 1.797143e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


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
