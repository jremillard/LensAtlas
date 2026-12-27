"""US10564396B2/embodiment-3: wide-angle lens, 5 elements, 1.95 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.95 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (4.355, 0.239, (1.544, 56)),
    (1.206, 0.431, None),
    (0.0, 0.015, None),  # 4: stop
    (7.801, 0.586, (1.544, 56)),  # 5
    (-0.962, 0.034, None),
    (2.82, 0.232, (1.661, 20.4)),
    (1.31, 0.126, None),
    (15.368, 0.876, (1.544, 56)),
    (-1.234, 0.51, None),  # 10
    (3.532, 0.57, (1.661, 20.4)),
    (1.034, 0.435, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.211, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (9.6723, 4.3859e-01, -5.0774e-01, 5.3947e-01, -3.177e-01, -1.252e-01, 1.2916e-01),
    3: (2.8918, 6.467e-01, -4.5381e-01, 1.9094e+00, -9.8293e+00, 4.3193e+01, -7.5158e+01),
    5: (-23.749, -4.6974e-02, -3.3845e-01, 2.5027e-01, -3.5298e+00, 5.1526e+00, -1.6906e+00),
    6: (-2.1456, -2.1751e-01, -3.4902e-01, 2.0335e+00, -1.1937e+01, 2.4954e+01, -2.0731e+01),
    7: (7.2938, -4.7478e-01, 9.7155e-01, -2.106e+00, 1.8556e+00, -3.8427e-02, -5.0287e-01),
    8: (-6.9348, -1.8694e-01, 6.1261e-01, -1.0486e+00, 8.6798e-01, -2.727e-01, 3.366e-03),
    9: (77.717, 1.3915e-01, -2.2566e-01, 6.7755e-01, -1.0352e+00, 7.5831e-01, -2.1487e-01),
    10: (-0.91395, -6.4427e-02, 1.6803e-01, -9.2834e-02, -1.3955e-01, 2.5958e-01, -9.4437e-02),
    11: (-70.293, -4.5703e-01, 2.5625e-01, -1.2547e-01, 1.8339e-02, -5.1094e-02, 3.1348e-02),
    12: (-7.1893, -2.0361e-01, 1.4559e-01, -7.5488e-02, 2.2465e-02, -3.866e-03, 3.05e-04),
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
