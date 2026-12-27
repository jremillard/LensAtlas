"""US10036873B2/embodiment-2: wide-angle lens, 6 elements, 2.62 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.62 / 1.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.273, 0.304, (1.544, 55.9)),  # 1
    (-2.796, 0.075, None),
    (0.992, 0.301, (1.515, 56.5)),
    (0.871, 0.234, None),
    (0.0, 0.102, None),  # 5: stop
    (7.727, 0.666, (1.544, 55.9)),
    (-1.23, 0.03, None),
    (12.375, 0.27, (1.66, 20.4)),
    (2.324, 0.492, None),
    (-1.084, 0.602, (1.544, 55.9)),  # 10
    (-0.728, 0.04, None),
    (1.652, 0.442, (1.639, 23.5)),
    (0.864, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.383, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-71.311, 1.1743e-01, -7.2426e-02, 3.8003e-02, -7.9509e-03, 0.0, 0.0, 0.0),
    2: (-69.848, 1.0572e-01, -7.5048e-02, 6.1201e-02, -1.8856e-02, 0.0, 0.0, 0.0),
    3: (-0.7157, -5.0713e-02, -3.4419e-01, 5.4864e-01, -4.001e-01, 0.0, 0.0, 0.0),
    4: (-3.3207, 2.35e-01, -2.1137e-01, 1.3803e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, -3.3636e-02, -1.5431e-01, 2.7783e-01, -8.0092e-01, 0.0, 0.0, 0.0),
    7: (-1.7348, -1.0548e-01, 1.6806e-01, -1.122e+00, 1.8553e+00, -1.3752e+00, 0.0, 0.0),
    8: (48.422, -2.9688e-01, 6.561e-01, -1.7488e+00, 2.6414e+00, -2.0839e+00, 7.0793e-01, 0.0),
    9: (-19.643, -1.3814e-01, 2.8313e-01, -5.0703e-01, 5.4571e-01, -3.0528e-01, 7.4431e-02, 0.0),
    10: (-0.89745, 1.208e-01, -3.7127e-01, 9.5745e-01, -5.7183e-01, -2.1161e-01, 3.2578e-01, -8.9311e-02),
    11: (-4.7053, -6.9395e-01, 1.4355e+00, -2.345e+00, 2.656e+00, -1.6842e+00, 5.4246e-01, -6.9854e-02),
    12: (-0.61276, -2.6857e-01, 1.6007e-01, -6.9018e-02, 1.8902e-02, -3.1184e-03, 2.813e-04, -1.0725e-05),
    13: (-5.5667, -9.7006e-02, 4.5669e-02, -1.3189e-02, 1.9318e-03, -7.3584e-05, -1.1654e-05, 9.9606e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
