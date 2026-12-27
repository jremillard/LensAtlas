"""US10429617B2/embodiment-5: miniature camera lens, 7 elements, 1.946 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.946 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.11669021, 10.52, (1.544, 55.96)),  # 1
    (2.996782255, 22.036, None),
    (-27.470082, 15.46, (1.643, 22.47)),
    (-13.55356119, 4.439, None),
    (0.0, 0.201, None),  # 5: stop
    (9.700890815, 2.939, (1.535, 56.27)),
    (-6.272801427, 0.571, None),
    (-8.328325349, 0.754, (1.643, 22.47)),
    (8.301904277, 0.282, None),
    (14.35062563, 2.617, (1.544, 55.96)),  # 10
    (-5.325968663, 0.209, None),
    (-93.13918811, 2.407, (1.544, 55.96)),
    (-5.337686817, 0.212, None),
    (-6.715889361, 0.674, (1.643, 22.47)),
    (123.3131021, 1.69, None),  # 15
    (0.0, 1.4, (1.517, 64.2)),
    (0.0, 0.653, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.97943, 4.039217e-06, -7.581391e-09, 3.767506e-12, -5.381842e-16, 0.0, 0.0),
    2: (-0.9039588, -8.423909e-04, 1.906965e-05, -2.540042e-07, 1.240046e-09, -1.022898e-15, -4.220392e-25),
    3: (0.0, -3.251898e-05, 6.980441e-08, 8.673362e-10, 4.653024e-12, -5.162291e-14, -5.198991e-23),
    4: (-1.255837, 1.802094e-04, -1.849792e-06, 1.922355e-08, -6.989719e-11, 1.040584e-13, -4.519855e-25),
    6: (0.0, -1.512598e-04, -1.583704e-04, 8.660024e-06, -2.180796e-06, -1.922407e-18, -3.749962e-25),
    7: (0.0, 1.542011e-04, -3.789516e-04, 2.188677e-05, -1.073298e-06, -4.541726e-18, -3.748273e-25),
    8: (0.0, -3.222794e-03, -2.007473e-04, 2.810565e-05, -3.598468e-07, 4.492257e-19, -3.750441e-25),
    9: (0.0, -3.237022e-03, 1.257302e-04, -4.01111e-06, -9.718075e-08, 2.519247e-18, -3.747147e-25),
    10: (0.0, -3.860107e-04, -8.683372e-06, 9.981464e-07, -9.176555e-08, -1.526479e-18, -3.750304e-25),
    11: (0.0, 1.568167e-03, 6.40039e-06, 2.63664e-06, 1.648502e-07, -2.749622e-17, -3.750941e-25),
    12: (0.0, -1.527398e-04, -1.288686e-04, 5.310242e-06, -7.00104e-08, 2.52213e-17, -3.749005e-25),
    13: (0.0, 1.511842e-03, 2.639496e-06, -1.236299e-07, 7.598682e-08, -2.851015e-17, -3.754816e-25),
    14: (0.0, 1.510367e-03, 4.840919e-05, -6.096971e-07, -1.457904e-08, 1.080894e-17, -3.730912e-25),
    15: (0.0, -1.342388e-04, 2.045603e-06, -1.180844e-07, -7.765985e-09, 8.534476e-18, -3.792771e-25),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
