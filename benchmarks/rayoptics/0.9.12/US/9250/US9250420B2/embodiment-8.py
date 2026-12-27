"""US9250420B2/embodiment-8: miniature camera lens, 5 elements, 2.38 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.38 / 1.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.096, None),  # 1: stop
    (1.626, 0.342, (1.544, 55.9)),
    (3.475, 0.025, None),
    (0.0, 0.127, None),
    (-62.637, 0.309, (1.535, 55.7)),  # 5
    (-1.261, 0.03, None),
    (-2.563, 0.15, (1.634, 23.8)),
    (5.414, 0.223, None),
    (-1.036, 0.445, (1.544, 55.9)),
    (-0.82, 0.03, None),  # 10
    (1.021, 0.32, (1.634, 23.8)),
    (0.879, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.499, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.9519, 1.164e-02, 5.999e-03, -1.5214e+00, 4.4143e+00, -5.8941e+00, 0.0, 0.0),
    3: (-0.80711, -1.1483e-01, 4.4619e-02, -2.6798e+00, 3.3975e+00, -1.6654e+00, 0.0, 0.0),
    5: (1.0, -4.182e-02, -1.8498e-01, -2.312e+00, 3.5831e+00, 1.3747e+00, -3.0894e+00, 0.0),
    6: (-7.3958, -1.6302e-01, -2.7721e+00, 2.6684e+01, -1.2703e+02, 3.1989e+02, -3.8998e+02, 1.8214e+02),
    7: (-9.9657, -4.5092e-01, 2.1458e-02, 7.4189e-01, -1.9508e+00, 5.9837e+00, -5.1797e+00, 6.503e-11),
    8: (-90.0, -3.0674e-01, 4.6677e-01, -1.2922e+00, 2.5293e+00, -2.366e+00, 8.5381e-01, -9.4548e-11),
    9: (-1.8784, 2.4318e-01, -3.8301e-01, -1.6006e+00, 8.0573e+00, -1.034e+01, 4.3871e+00, -1.1127e-01),
    10: (-1.244, 1.9637e-01, -1.4671e+00, 5.9954e+00, -1.4937e+01, 2.1955e+01, -1.6156e+01, 4.5946e+00),
    11: (-1.8749, -2.1854e-01, 2.9421e-01, -2.872e-01, 1.8283e-01, -7.0998e-02, 1.4995e-02, -1.3087e-03),
    12: (-4.3028, 2.5919e-02, -1.0328e-02, -2.6851e-02, 3.1572e-02, -1.5526e-02, 3.5854e-03, -3.1915e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
