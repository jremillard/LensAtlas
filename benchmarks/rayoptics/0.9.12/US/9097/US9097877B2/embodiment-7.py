"""US9097877B2/embodiment-7: wide-angle lens, 5 elements, 2.72 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.72 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.188, 0.383, (1.544, 55.9)),  # 1
    (12.632, 0.027, None),
    (0.0, 0.296, None),  # 3: stop
    (15.345, 0.425, (1.544, 55.9)),
    (-5.407, 0.221, None),  # 5
    (-1.066, 0.561, (1.544, 55.9)),
    (-0.849, 0.041, None),
    (3.775, 0.463, (1.65, 21.4)),
    (0.772, 0.051, None),
    (0.726, 0.653, (1.544, 55.9)),  # 10
    (1.512, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.17, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.52772, -3.4266e-02, -1.1618e-01, 1.3792e-01, -1.7707e-01, -4.4884e-01, 6.8414e-01, -3.3394e-01),
    2: (1.0, -8.0267e-02, -1.862e-01, 3.2938e-02, 4.7509e-01, -1.998e+00, 1.3292e+00, 3.4668e-02),
    4: (-49.959, -1.5833e-01, -2.5361e-01, -2.0226e-01, -4.3417e-01, -3.2621e-01, -2.0491e+00, 2.0627e+00),
    5: (17.98, -1.0926e-01, -9.5155e-02, -9.4075e-02, -1.6476e-02, -1.76e-02, -9.9373e-02, 1.6115e-01),
    6: (-4.6788, -2.131e-01, -5.4449e-01, 1.8894e+00, -1.7996e+00, 8.3118e-01, -1.9132e-01, 2.1871e-02),
    7: (-0.67303, 1.3692e-02, -6.8519e-01, 3.1259e+00, -6.8233e+00, 8.4719e+00, -5.4082e+00, 1.3887e+00),
    8: (5.7197, -5.3893e-01, 3.6319e-01, 3.9164e-01, -1.7118e+00, 2.2887e+00, -1.475e+00, 3.6859e-01),
    9: (-23.876, -2.7172e-01, 2.0334e-01, -2.689e-02, -4.4315e-02, 2.2495e-02, -3.9733e-03, 2.556e-04),
    10: (-24.751, -2.1758e-01, 2.8097e-01, -1.6775e-01, 5.4959e-02, -1.0291e-02, 1.0305e-03, -4.2462e-05),
    11: (-11.264, -6.4325e-03, -2.5217e-02, 2.0029e-02, -7.4492e-03, 1.5031e-03, -1.5945e-04, 6.898e-06),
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
