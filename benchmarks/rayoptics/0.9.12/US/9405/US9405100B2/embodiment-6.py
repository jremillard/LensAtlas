"""US9405100B2/embodiment-6: miniature camera lens, 6 elements, 3.62 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.62 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.148, None),  # 1: stop
    (1.962, 0.418, (1.544, 55.9)),
    (14.881, 0.05, None),
    (2.961, 0.24, (1.64, 23.3)),
    (1.692, 0.185, None),  # 5
    (3.007, 0.362, (1.544, 55.9)),
    (4.745, 0.321, None),
    (-12.116, 0.435, (1.544, 55.9)),
    (-1.9, 0.3, None),
    (-0.916, 0.25, (1.64, 23.3)),  # 10
    (-1.367, 0.128, None),
    (1.31, 0.787, (1.53, 55.8)),
    (1.075, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.426, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.46664, -2.1799e-04, 1.3945e-02, 5.2083e-04, -7.4073e-02, 1.711e-01, -1.4692e-01, 0.0),
    3: (-40.0, -5.3426e-02, 1.7055e-01, -2.5636e-01, -3.8467e-02, 7.3654e-02, -6.9236e-02, 0.0),
    4: (-30.098, -6.9007e-02, 6.3894e-02, -6.9036e-02, -3.1084e-01, 7.7073e-02, 2.8732e-02, 0.0),
    5: (-7.5608, -3.8393e-02, 9.334e-03, 7.0595e-02, -3.5385e-01, 2.6333e-01, -4.5979e-02, 0.0),
    6: (-4.8799, -9.5062e-02, -3.7983e-02, 7.2969e-02, -1.9872e-02, 1.8507e-02, 0.0, 0.0),
    7: (1.9273, -9.2795e-02, -3.5163e-02, -6.9952e-02, 5.1614e-02, 3.6115e-02, 0.0, 0.0),
    8: (-1.0, -8.7034e-02, -2.2875e-02, 2.4491e-02, -7.1043e-02, -2.0087e-02, 1.8513e-01, -1.0137e-01),
    9: (1.0135, -4.583e-02, -4.7613e-03, 3.7893e-02, 5.4155e-02, -6.8905e-03, -1.018e-02, 0.0),
    10: (-6.1714, -1.0529e-01, -2.1382e-02, 1.6663e-01, -7.8022e-02, -1.2281e-02, 1.147e-02, -1.7129e-03),
    11: (-0.63844, 1.3602e-01, -6.0425e-02, 2.3794e-02, 1.48e-02, -4.3372e-03, -4.6163e-03, 1.447e-03),
    12: (-12.851, -1.7692e-01, 9.2596e-02, -5.8046e-02, 3.2694e-02, -1.0164e-02, 1.5482e-03, -9.1665e-05),
    13: (-5.3345, -8.0147e-02, 3.3015e-02, -1.2613e-02, 3.5304e-03, -6.5395e-04, 6.9323e-05, -3.0797e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
