"""USRE46747E/embodiment-8: miniature camera lens, 5 elements, 2.94 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.94 / 2.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.148, None),  # 1: stop
    (1.07008, 0.449, (1.544, 55.9)),
    (9.3885, 0.03, None),
    (0.0, 0.03, None),
    (84.6527, 0.24, (1.64, 23.3)),  # 5
    (3.2775, 0.219, None),
    (6.451, 0.256, (1.544, 55.9)),
    (6.8458, 0.337, None),
    (-2.56874, 0.282, (1.64, 23.3)),
    (-3.7654, 0.047, None),  # 10
    (1.23803, 0.593, (1.544, 55.9)),
    (1.05373, 0.4, None),
    (0.0, 0.11, (1.516, 64.1)),
    (0.0, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.125115, -3.24904e-02, 8.31961e-02, -9.69593e-01, 1.70029e+00, -1.95301e+00, -1.40784e+00, 0.0),
    3: (14.3813, -3.46578e-01, 8.25956e-01, -2.88251e+00, 1.72981e+00, 8.05134e+00, -1.02407e+01, 0.0),
    5: (-90.0, -2.71748e-01, 1.45537e+00, -2.81983e+00, -9.98196e-01, 1.77489e+01, -1.73755e+01, 0.0),
    6: (-90.0, 2.01805e-01, 3.91515e-01, -7.55601e-01, 5.89497e+00, -2.12222e+01, 3.13853e+01, 0.0),
    7: (-16.2971, -5.12661e-01, -2.1839e-01, 2.80932e+00, -8.73332e+00, 1.29551e+00, 3.83345e+01, -5.539e+01),
    8: (-100.0, -2.44016e-01, -8.7837e-01, 2.90423e+00, -5.3189e+00, 4.94594e+00, -9.45588e-01, 0.0),
    9: (-90.0, 3.33352e-01, -1.51045e+00, 4.50617e+00, -1.73903e+01, 3.7307e+01, -4.09507e+01, 1.77252e+01),
    10: (-20.7918, -1.26866e-01, 1.52241e+00, -5.54351e+00, 8.99824e+00, -8.05875e+00, 3.84242e+00, -7.5472e-01),
    11: (-21.3912, -4.00253e-01, 2.66439e-01, -6.98977e-02, 1.61916e-03, 3.70311e-03, -8.23655e-04, 0.0),
    12: (-7.6874, -2.16002e-01, 1.10894e-01, -3.63247e-02, 4.7295e-03, 9.41363e-05, -4.20686e-05, 3.85845e-05),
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
