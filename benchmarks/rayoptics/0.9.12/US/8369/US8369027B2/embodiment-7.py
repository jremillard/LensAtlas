"""US8369027B2/embodiment-7: miniature camera lens, 5 elements, 3.11 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.11 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.41272, 0.457, (1.544, 55.9)),  # 1
    (29.3111, 0.034, None),
    (0.0, 0.026, None),  # 3: stop
    (3.1764, 0.251, (1.64, 23.3)),
    (1.71821, 0.428, None),  # 5
    (-3.7129, 0.25, (1.633, 23.4)),
    (14.1457, 0.07, None),
    (9.4699, 0.928, (1.544, 55.9)),
    (-0.63079, 0.196, None),
    (-2.00881, 0.267, (1.535, 56.3)),  # 10
    (0.98233, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.68757, 3.15647e-01, -4.21722e-01, 3.5138e-01, 1.44995e-01, -1.21066e+00, 1.0231e+00, -1.19752e-01),
    2: (-1.0, -3.32685e-01, 1.08713e+00, -2.51829e+00, 3.27843e+00, -3.00849e+00, 2.67001e+00, -1.08741e+00),
    4: (-1.0, -4.29022e-01, 1.64055e+00, -3.58456e+00, 4.44987e+00, 3.15951e-01, -6.95011e+00, 6.85884e+00),
    5: (-1.94488, -1.2451e-01, 3.63775e-01, 9.86373e-01, -3.97732e+00, 4.79622e+00, -4.58203e-01, -2.73778e-01),
    6: (16.5886, -3.02003e-01, -5.50238e-01, 7.02581e-01, 1.82041e+00, -2.51988e+00, 6.83241e-01, 0.0),
    7: (-1.0, -5.11159e-01, 4.92177e-01, -6.44266e-01, 9.26992e-01, -5.68541e-01, 1.09519e-01, 0.0),
    8: (-1.0, -4.47338e-01, 9.85229e-01, -1.22259e+00, 1.09616e+00, -6.77275e-01, 2.31537e-01, -3.0672e-02),
    9: (-3.15705, -3.23393e-01, 4.36546e-01, -4.225e-01, 4.22465e-01, -2.19041e-01, 3.13952e-02, 3.95393e-03),
    10: (-1.0, -4.19233e-04, 1.69346e-02, 3.28201e-02, -4.63797e-02, 2.95397e-02, -9.81841e-03, 1.29579e-03),
    11: (-10.6468, -1.54132e-01, 1.15191e-01, -6.86652e-02, 2.59555e-02, -5.37428e-03, 4.5956e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
