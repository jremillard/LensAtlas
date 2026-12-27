"""US9835822B2/embodiment-10: miniature camera lens, 8 elements, 6.14 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.14 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.979, 0.98, (1.544, 55.9)),  # 1
    (-26.178, 0.035, None),
    (0.0, 0.035, None),  # 3: stop
    (9.046, 0.505, (1.639, 23.5)),
    (3.663, 0.404, None),  # 5
    (-40.783, 0.22, (1.639, 23.5)),
    (55.598, 0.087, None),
    (18.951, 0.704, (1.544, 55.9)),
    (-41.522, 0.17, None),
    (8.111, 0.312, (1.544, 55.9)),  # 10
    (12.158, 0.268, None),
    (-5.241, 0.608, (1.544, 55.9)),
    (-3.028, 0.295, None),
    (8.05, 0.753, (1.544, 55.9)),
    (4.569, 0.553, None),  # 15
    (5.287, 0.731, (1.544, 55.9)),
    (2.395, 0.6, None),
    (0.0, 0.328, (1.517, 64.2)),
    (0.0, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.11148, 8.8488e-04, -2.6258e-03, 2.3856e-03, -1.2197e-03, 3.0873e-04, -3.4098e-05, 0.0),
    2: (-6.2724, -2.8771e-02, 3.7152e-02, -2.1633e-02, 6.9571e-03, -1.192e-03, 8.2403e-05, 0.0),
    4: (-90.0, -4.1644e-02, 4.3451e-02, -2.3216e-02, 7.0528e-03, -1.1181e-03, 7.8527e-05, 0.0),
    5: (-27.858, 2.3974e-02, -2.7845e-02, 2.1016e-02, -1.0072e-02, 2.4771e-03, -2.5471e-04, 0.0),
    6: (90.0, -8.9616e-03, -3.25e-03, 1.5573e-03, -1.0724e-03, 9.612e-05, -1.2877e-05, 0.0),
    7: (57.785, -1.1613e-03, 2.5336e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -7.2005e-03, 2.0708e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (90.0, -1.5313e-02, -2.66e-03, -1.5811e-04, -1.249e-04, 1.5688e-05, 0.0, 0.0),
    10: (-90.0, -1.1144e-02, -6.0561e-03, -1.2628e-03, 3.181e-04, 3.7125e-05, 0.0, 0.0),
    11: (28.087, -3.6581e-02, 1.0973e-02, -4.9662e-03, -2.2111e-03, 2.3378e-03, -6.3497e-04, 5.7425e-05),
    12: (2.7305, -1.264e-02, 2.5183e-02, -1.9182e-02, 7.3637e-03, -1.2939e-03, 7.4233e-05, 0.0),
    13: (-12.349, -4.6138e-02, 2.8088e-02, -1.357e-02, 3.9669e-03, -6.0252e-04, 3.7516e-05, 0.0),
    14: (-8.6451, -1.8503e-02, 5.128e-03, -3.8425e-03, 9.0824e-04, -1.3407e-04, 9.4084e-06, 0.0),
    15: (-33.055, -7.1996e-03, 2.1049e-03, -1.1926e-03, 2.0077e-04, -1.2997e-05, 2.6626e-07, 0.0),
    16: (-0.42717, -9.6192e-02, 2.0466e-02, -2.6027e-03, 2.4728e-04, -1.7061e-05, 7.1256e-07, -1.3116e-08),
    17: (-1.7325, -7.1224e-02, 1.7893e-02, -3.3474e-03, 4.1579e-04, -3.136e-05, 1.2815e-06, -2.1579e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
