"""US11137574B2/embodiment-4: wide-angle lens, 4 elements, 2.33 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.33 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.147, 0.318, (1.544, 56)),  # 1
    (2.199, 0.1, None),
    (0.0, 0.139, None),  # 3: stop
    (-2.347, 0.2, (1.66, 20.4)),
    (-2.626, 0.299, None),  # 5
    (-3.182, 0.526, (1.544, 56)),
    (-0.815, 0.1, None),
    (2.635, 0.276, (1.607, 26.6)),
    (1.064, 0.369, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.821, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.13811, 5.3226e-02, 5.9767e-01, -8.7037e-01, 1.7958e-02, 4.6638e+00, 0.0, 0.0),
    2: (-3.356, 2.7159e-01, -1.0941e+00, 7.4633e+00, -1.6055e+01, 8.4728e+00, 7.1444e+00, 0.0),
    4: (3.0062, -2.2874e-01, -1.3919e-01, -1.0153e+00, 6.2843e+00, -2.2508e+01, 0.0, 0.0),
    5: (6.7394, -1.1344e-01, 5.6693e-02, -2.277e-01, 1.968e+00, -7.4476e+00, 0.0, 0.0),
    6: (9.5125, -8.4583e-02, -6.2586e-02, 4.0153e-01, -3.7154e-02, -2.7143e-01, 1.771e-01, -1.3997e-01),
    7: (-1.0036, 1.7193e-01, -3.413e-01, 2.4412e-01, -1.7821e-01, 3.3867e-01, 2.5605e-02, 9.5024e-04),
    8: (-82.571, 7.9393e-03, -1.5692e-01, 2.0693e-01, -1.4714e-01, 5.9182e-02, -1.2077e-02, -2.4636e-04),
    9: (-9.0403, -5.772e-02, 2.7466e-02, -3.2114e-02, 2.5975e-02, -1.1824e-02, 2.7324e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
