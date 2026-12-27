"""US10571660B2/embodiment-1: wide-angle lens, 5 elements, 2.19 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.19 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.04, None),  # 1: stop
    (1.619, 0.38, (1.545, 56.1)),
    (15.067, -0.001, None),
    (0.0, 0.181, None),
    (-4.555, 0.534, (1.544, 56)),  # 5
    (-1.219, 0.231, None),
    (-0.45, 0.3, (1.669, 19.5)),
    (-0.603, 0.03, None),
    (1.379, 0.3, (1.66, 20.4)),
    (0.603, 0.03, None),  # 10
    (0.608, 0.532, (1.544, 56)),
    (1.271, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0193, -1.0616e-01, -2.9045e-01, 8.4706e-01, -4.4226e+00, 0.0, 0.0, 0.0),
    3: (-55.328, -3.0635e-01, -8.7079e-01, 5.1068e-01, -4.7947e+00, 0.0, 0.0, 0.0),
    5: (-68.97, -5.029e-01, -2.5805e+00, 1.1665e+01, -5.6171e+01, 8.861e+01, -4.1566e+01, -4.7768e-02),
    6: (-18.357, -1.3527e+00, 2.4869e+00, -7.8283e+00, 1.3772e+01, -1.0186e+01, 2.5862e+00, 0.0),
    7: (-2.1587, -6.0083e-01, -3.8188e-01, 3.1917e+00, -2.6863e+00, 4.17e-01, 1.9772e-01, 0.0),
    8: (-2.191, -2.2544e-01, -3.0028e-01, 2.0542e+00, -2.9702e+00, 1.558e+00, 0.0, 0.0),
    9: (-2.3965, -5.6143e-01, 8.4651e-01, -1.213e+00, 1.102e+00, -6.6753e-01, 2.3568e-01, -3.2583e-02),
    10: (-5.302, -2.806e-01, 2.6643e-01, -2.4326e-01, 1.3512e-01, -4.2107e-02, 7.0179e-03, -4.9002e-04),
    11: (-4.8161, -2.0612e-01, 8.5384e-02, -3.3996e-02, 1.5832e-02, -4.6383e-03, 7.0803e-04, -4.5463e-05),
    12: (-7.7491, -3.4072e-02, -2.5672e-02, 2.2341e-02, -7.9231e-03, 1.1257e-03, -1.6041e-05, -5.6953e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
