"""US10578838B2/embodiment-5: miniature camera lens, 5 elements, 5.09 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.09 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.435, None),  # 1: stop
    (1.294, 0.599, (1.545, 56)),
    (11.077, 0.127, None),
    (-9.827, 0.24, (1.66, 20.4)),
    (4.008, 0.278, None),  # 5
    (0.0, 0.129, None),
    (13.788, 0.336, (1.66, 20.4)),
    (-44.78, 0.359, None),
    (-5.077, 0.31, (1.566, 37.4)),
    (-5.461, 1.082, None),  # 10
    (-4.338, 0.471, (1.544, 56)),
    (7.263, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.14065, 5.4645e-03, 3.9073e-02, -2.8221e-02, 3.4461e-03, 4.4285e-02, 0.0, 0.0),
    3: (-98.143, -6.4288e-03, 3.6556e-01, -1.0488e+00, 1.6999e+00, -1.0251e+00, 0.0, 0.0),
    4: (75.471, 6.6345e-02, 4.9952e-01, -1.752e+00, 3.4478e+00, -3.2579e+00, 9.5517e-01, 0.0),
    5: (9.8211, 3.629e-02, 7.839e-01, -3.1167e+00, 7.8149e+00, -9.5704e+00, 4.4723e+00, 0.0),
    7: (2.0568, -1.8011e-01, 1.8313e-01, -3.2459e-01, 1.0244e+00, -9.3237e-01, 2.4431e-01, 0.0),
    8: (78.192, -2.1998e-01, 3.4738e-02, 2.0911e-01, -2.5477e-01, 4.3813e-01, -2.3942e-01, 0.0),
    9: (8.1141, -1.7678e-01, -2.6233e-02, -2.1901e-02, 3.6756e-01, -3.9377e-01, 1.4661e-01, -2.5763e-02),
    10: (-2.856, -3.247e-02, -5.1734e-02, 1.6184e-01, -1.0578e-01, 1.1664e-02, 8.9719e-03, -2.3099e-03),
    11: (-16.756, -1.6039e-01, 1.1722e-01, -6.0843e-02, 2.1812e-02, -4.678e-03, 5.36e-04, -2.5224e-05),
    12: (6.6646, -1.5049e-01, 8.7396e-02, -4.0851e-02, 1.2407e-02, -2.3592e-03, 2.5107e-04, -1.1079e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
