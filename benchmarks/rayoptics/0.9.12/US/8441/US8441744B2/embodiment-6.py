"""US8441744B2/embodiment-6: miniature camera lens, 4 elements, 4.28 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.28 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.124, None),  # 1: stop
    (1.61447, 0.604, (1.544, 55.9)),
    (5.3061, 0.05, None),
    (6.3956, 0.3, (1.544, 55.9)),
    (47.3934, 0.621, None),  # 5
    (-0.94731, 0.401, (1.632, 23.4)),
    (-1.34969, 0.401, None),
    (2.59443, 1.07, (1.544, 55.9)),
    (2.13122, 0.8, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.414, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.35102, -2.06513e-02, -2.05216e-02, 1.07983e-01, -4.78369e-01, 1.9339e-01, 1.39943e-01, -3.32217e-01),
    3: (-1.0, -5.21844e-01, -2.86916e-02, 5.90663e-01, -3.96454e-01, -1.98789e-01, -9.49336e-02, 1.9685e-01),
    4: (-1.0, -4.95537e-01, 1.1824e-01, 6.02079e-01, -2.07234e-01, -1.80119e-01, -5.28239e-01, 5.99525e-01),
    5: (10.0, -5.05792e-02, 9.32459e-02, 1.06922e-01, -4.27892e-01, 4.08541e-01, 1.53861e-02, -2.09721e-01),
    6: (-5.08322, -6.008e-01, 6.16625e-01, -5.74393e-01, 2.85017e-01, 1.30774e-01, 1.72731e-01, -3.37538e-01),
    7: (-0.654123, -1.07435e-01, 1.50357e-01, -1.07933e-01, 1.36988e-01, 1.45297e-03, -4.14221e-02, 1.04626e-02),
    8: (-29.6752, -1.12197e-01, 4.24188e-02, -1.21945e-02, 1.07456e-03, 3.05246e-04, -3.59234e-05, -1.60375e-06),
    9: (-11.4591, -6.43889e-02, 1.76053e-02, -4.52218e-03, 4.81208e-04, -3.95752e-06, -4.08105e-07, -4.72349e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
