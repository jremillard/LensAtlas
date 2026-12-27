"""US9625680B2/embodiment-7: wide-angle lens, 5 elements, 2.63 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.63 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.038, None),  # 1: stop
    (2.202, 0.393, (1.544, 55.9)),
    (30.913, 0.252, None),
    (-10.024, 0.449, (1.544, 55.9)),
    (-1.355, 0.134, None),  # 5
    (-0.625, 0.558, (1.514, 56.8)),
    (-0.925, 0.05, None),
    (-1.457, 0.283, (1.64, 23.3)),
    (-2.901, 0.05, None),
    (0.952, 0.65, (1.544, 55.9)),  # 10
    (1.249, 0.9, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.281, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.4327, -4.0079e-02, 6.3218e-01, -2.4009e+01, 2.6905e+02, -1.4551e+03, 3.8033e+03, -3.8582e+03),
    3: (-1.0, -1.9236e-01, 9.0679e-02, -3.6249e+00, 2.0269e+01, -7.1546e+01, 1.3512e+02, -1.0578e+02),
    4: (5.0, -7.0399e-02, -1.6038e+00, 4.2459e+00, -1.3819e+01, 8.66e+00, 8.9198e+00, 0.0),
    5: (-7.9032, 1.2121e-01, -2.8824e+00, 1.3882e+01, -4.2953e+01, 7.5287e+01, -7.0845e+01, 2.7729e+01),
    6: (-3.561, -3.3073e-01, -1.3284e-01, 1.787e+00, 1.031e+00, -7.6744e+00, 7.6881e+00, -2.4823e+00),
    7: (-0.5069, -2.902e+00, 1.3916e+01, -3.6756e+01, 5.8119e+01, -5.2249e+01, 2.4546e+01, -4.713e+00),
    8: (-1.0, -3.3078e+00, 1.1967e+01, -2.4227e+01, 2.8718e+01, -1.9432e+01, 6.9961e+00, -1.0804e+00),
    9: (-9.7752, -1.1959e+00, 2.801e+00, -3.8205e+00, 3.0807e+00, -1.4112e+00, 3.4412e-01, -3.5489e-02),
    10: (-10.098, 1.8388e-01, -2.0655e-01, 9.9153e-02, -2.5501e-02, 3.4152e-03, -1.8707e-04, 0.0),
    11: (-4.2747, 6.0747e-02, -7.5716e-02, 3.1635e-02, -6.6902e-03, 7.1233e-04, -3.0511e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
