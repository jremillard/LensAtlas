"""US12000991B2/embodiment-5: wide-angle lens, 5 elements, 1.55 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.55 / 2.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-72.9927, 0.443, (1.529, 58)),  # 1
    (1.0218, 0.689, None),
    (1.3763, 0.723, (1.587, 28.3)),
    (2.7967, 0.195, None),
    (0.0, -0.032, None),  # 5: stop
    (2.6665, 0.54, (1.529, 58)),
    (-1.3476, 0.102, None),
    (0.0, 0.262, None),
    (-169.4915, 0.313, (1.701, 14.9)),
    (1.8938, 0.228, None),  # 10
    (0.8967, 0.852, (1.529, 58)),
    (2.2376, 0.497, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-90.0, 8.9007e-02, -5.15751e-02, 2.22693e-02, -6.54343e-03, 1.2732e-03, -1.46388e-04, 7.58541e-06, 0.0, 0.0, 0.0),
    2: (-0.71438, 3.49799e-02, 5.17732e-02, -2.35633e-01, 1.50815e-01, -2.23717e-02, -1.59791e-02, 7.83378e-03, -7.73613e-04, 0.0, 0.0),
    3: (-4.83802, 1.19649e-02, -1.45188e-01, -4.07409e-01, 9.07974e-01, -6.09317e-01, 1.4096e-01, 0.0, 0.0, 0.0, 0.0),
    4: (22.0185, -9.14536e-02, -2.02046e-01, 2.34022e+00, -6.49854e+00, 1.23687e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-2.35356, 2.7791e-02, 4.28263e-01, -2.2098e+00, 9.52317e+00, -1.14483e+01, 4.10448e+00, 0.0, 0.0, 0.0, 0.0),
    7: (1.13669, -1.21496e-01, -9.5883e-01, 1.19303e+01, -7.59646e+01, 2.64621e+02, -4.74426e+02, 3.59057e+02, 0.0, 0.0, 0.0),
    9: (0.0, -1.14658e+00, 6.95507e+00, -5.21827e+01, 2.678e+02, -9.24366e+02, 2.03594e+03, -2.70138e+03, 1.90531e+03, -5.18613e+02, 0.0),
    10: (-73.604, -6.04711e-01, 1.49296e+00, -3.03445e+00, 3.88143e+00, -3.02551e+00, 1.2985e+00, -2.28626e-01, 0.0, 0.0, 0.0),
    11: (-7.57152, -1.07681e-01, 1.23922e-01, -8.87316e-02, 4.08512e-02, -1.22667e-02, 2.35478e-03, -2.76418e-04, 1.80511e-05, -5.03994e-07, 0.0),
    12: (-1.03818, -1.99268e-01, 1.575e-01, -9.9485e-02, 4.81116e-02, -1.71957e-02, 4.32886e-03, -7.31425e-04, 7.77586e-05, -4.64047e-06, 1.17196e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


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
