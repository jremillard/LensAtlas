"""US9857563B2/embodiment-8: miniature camera lens, 6 elements, 6.47 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.47 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.662, None),  # 1: stop
    (1.686, 1.105, (1.544, 56)),
    (-28.254, 0.199, None),
    (9.989, 0.23, (1.66, 20.4)),
    (3.022, 0.387, None),  # 5
    (-3.856, 0.24, (1.639, 23.5)),
    (9.338, 0.079, None),
    (2.484, 0.3, (1.639, 23.5)),
    (5.376, 1.16, None),
    (-9.013, 0.31, (1.544, 56)),  # 10
    (5.511, 0.073, None),
    (-19.843, 1.031, (1.66, 20.4)),
    (-11.497, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.32, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29071, 7.4082e-03, 7.7039e-04, 1.5402e-03, 0.0, 0.0, 0.0, 0.0),
    3: (61.14, 3.2309e-02, -3.1718e-02, 2.2129e-02, -6.1858e-03, 0.0, 0.0, 0.0),
    4: (30.962, 6.6831e-03, -1.0527e-01, 1.0563e-01, -2.9926e-02, 0.0, 0.0, 0.0),
    5: (-2.2707, 4.2087e-02, -7.6584e-02, -2.8711e-02, 9.8376e-02, -2.3397e-02, 0.0, 0.0),
    6: (-1.9165, 3.3887e-01, -3.083e-01, -1.8248e-01, 1.8875e-01, 1.7795e-01, -1.4176e-01, 0.0),
    7: (27.293, -1.2946e-01, 1.2408e+00, -2.9588e+00, 3.1339e+00, -1.5457e+00, 2.9461e-01, 0.0),
    8: (2.8904, -6.5627e-01, 1.4419e+00, -1.7538e+00, 1.1958e+00, -4.1578e-01, 4.7058e-02, 0.0),
    9: (-2.8816, -2.1981e-01, 2.6044e-01, 1.4883e-01, -2.4547e-01, 7.6105e-02, -3.6991e-03, 0.0),
    10: (10.539, -3.4059e-01, 2.7825e-01, -1.4147e-01, 5.1473e-02, -1.0764e-02, 9.1123e-04, 0.0),
    11: (2.0864, -2.2843e-01, 1.3475e-01, -3.8761e-02, 1.6667e-03, 1.2481e-03, -2.0258e-04, 7.8882e-06),
    12: (-41.499, 5.6855e-02, -6.7791e-02, 4.0292e-02, -1.2988e-02, 2.0342e-03, -1.1073e-04, -1.7932e-06),
    13: (-40.554, -3.8733e-02, 5.9812e-02, -4.9474e-02, 2.0022e-02, -4.294e-03, 4.6858e-04, -2.0458e-05),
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
