"""US10288845B2/embodiment-11: camera lens, 5 elements, 12.01 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 12.01 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.191, 2.695, (1.545, 56)),  # 1
    (-12.183, -0.095, None),
    (0.0, 0.435, None),  # 3: stop
    (-5.279, 0.705, (1.639, 23.3)),
    (5.235, 0.092, None),  # 5
    (3.395, 0.405, (1.544, 56)),
    (3.63, 0.634, None),
    (15.871, 0.35, (1.544, 56)),
    (4.064, 0.05, None),
    (3.649, 0.545, (1.66, 20.4)),  # 10
    (13.031, 0.499, None),
    (0.0, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.122, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.19599, -2.6802e-03, 2.5687e-03, -1.7762e-03, 6.3572e-04, -1.3185e-04, 1.4273e-05, -6.5183e-07),
    2: (17.468, 2.7225e-02, -1.985e-02, 7.7616e-03, -2.2047e-03, 3.8167e-04, -2.7327e-05, -2.1807e-07),
    4: (-30.78, 8.1656e-02, -9.4165e-02, 7.2158e-02, -3.6594e-02, 1.1255e-02, -1.846e-03, 1.2166e-04),
    5: (10.783, 2.0891e-01, -3.2159e-01, 1.82e-01, 1.0569e-01, -1.9606e-01, 9.4506e-02, -1.547e-02),
    6: (3.7985, 1.3316e-01, -2.9248e-01, 1.2596e-01, 2.1795e-01, -2.9513e-01, 1.3432e-01, -2.1632e-02),
    7: (4.8309, -2.0964e-02, 1.3009e-03, -8.968e-02, 2.2193e-01, -2.1163e-01, 9.2997e-02, -1.5774e-02),
    8: (-23.229, -2.506e-02, 1.6788e-02, -1.7816e-02, 7.7995e-03, -1.8301e-03, 1.6261e-03, -5.2514e-04),
    9: (-99.0, 1.0126e-01, -2.3031e-01, 3.8674e-01, -3.9845e-01, 2.2421e-01, -6.3451e-02, 7.0542e-03),
    10: (-12.42, -8.3408e-04, -5.4117e-02, 1.5845e-01, -1.8646e-01, 1.0641e-01, -2.9226e-02, 3.0774e-03),
    11: (12.765, -1.6554e-02, -1.591e-02, 2.9718e-02, -2.1882e-02, 7.5676e-03, -9.2294e-04, -2.8623e-05),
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
