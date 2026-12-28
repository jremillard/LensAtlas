"""US10422931B2/embodiment-1: miniature camera lens, 3 elements, 2.1 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 900.0
STOP = 1
EPD = 2.1 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.078, None),  # 1: stop
    (0.969, 0.406, (1.544, 55.9)),
    (-167.316, 0.229, None),
    (-0.78, 0.227, (1.639, 23.5)),
    (-1.066, 0.374, None),  # 5
    (1.396, 0.62, (1.544, 55.9)),
    (1.102, 0.276, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.323, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.1028, 8.3392e-01, 1.9691e-01, -2.1077e+01, 4.2214e+01, 2.054e+02, -7.9441e+02, 0.0),
    3: (90.0, -6.0359e-01, -1.5656e+00, -7.0711e+00, 5.1671e+01, -9.4328e+01, -1.9406e+01, 0.0),
    4: (0.088878, -1.1915e+00, 2.6178e+00, 1.5845e+01, 7.7122e+01, -5.7258e+02, 8.1201e+02, 0.0),
    5: (-6.233, -1.6556e+00, 5.6157e+00, 2.9542e+00, -5.4672e+01, 4.246e+02, -1.2395e+03, 1.1644e+03),
    6: (-19.346, -6.2824e-01, 8.5107e-01, -1.0146e+00, 1.3831e+00, -1.5704e+00, 9.8206e-01, -2.3734e-01),
    7: (-6.5948, -3.7701e-01, 3.8514e-01, -3.0104e-01, 1.3138e-01, -2.2044e-02, -4.7008e-03, 1.5685e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
