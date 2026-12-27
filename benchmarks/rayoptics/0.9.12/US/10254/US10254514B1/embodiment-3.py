"""US10254514B1/embodiment-3: miniature camera lens, 7 elements, 3.789 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.789 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # 1: stop
    (1.8206, 0.2, (1.6713, 19.24)),
    (1.4396, 0.06, None),
    (1.872, 0.459, (1.5445, 55.99)),
    (440.4658, 0.03, None),  # 5
    (3.0459, 0.205, (1.6713, 19.24)),
    (2.7084, 0.45, None),
    (7.561, 0.384, (1.7521, 25.05)),
    (5.1839, 0.344, None),
    (-2.7698, 0.835, (1.5352, 56.09)),  # 10
    (-0.8495, 0.02, None),
    (63.0261, 0.205, (1.5352, 56.09)),
    (9.1192, 0.225, None),
    (3.1466, 0.41, (1.9108, 35.25)),
    (1.161, 0.693, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2778, -1.0949e-01, 6.1466e-02, -1.3406e-01, 3.0775e-02, 3.5744e-03, 2.4598e-02, -1.1513e-02),
    3: (-6.8149, 3.5635e-02, -1.5937e-01, 1.8165e-01, -2.6709e-01, 3.9292e-02, 1.4208e-01, -6.3275e-02),
    4: (-9.3146, 7.0813e-02, -7.4723e-02, 2.4141e-01, -1.1025e-01, -1.2764e-01, 1.5123e-01, -4.5004e-02),
    5: (-99.008, -8.0096e-02, 5.8567e-02, 4.0403e-02, 1.624e-01, -1.1742e-01, 1.2089e-02, -4.8468e-02),
    6: (0.0, -4.7132e-02, -6.6498e-02, 1.3899e-02, 1.8756e-02, -1.3458e-02, -1.0719e-01, 4.9222e-02),
    7: (0.0, -2.0464e-02, -3.8673e-02, -1.2354e-01, 1.0755e-01, 1.7908e-02, -1.7186e-01, 1.0207e-01),
    8: (45.822, -1.4921e-01, -7.7362e-03, -1.9246e-02, 2.4314e-02, 6.3896e-03, -4.0533e-02, 1.0452e-02),
    9: (5.4189, -9.8791e-02, 1.7576e-03, 3.0647e-03, 1.6285e-03, 2.3678e-03, -1.2494e-03, 8.597e-05),
    10: (1.2402, 1.7571e-02, 2.1693e-02, -9.8676e-03, -2.7004e-05, 1.296e-03, 3.3866e-04, -3.2023e-04),
    11: (-2.6851, -7.5212e-02, 3.2001e-02, -1.027e-03, -4.8579e-04, -9.1531e-05, -1.274e-05, -6.0095e-06),
    12: (68.379, -3.9348e-03, -5.7748e-04, -5.4212e-05, -1.582e-04, 3.3925e-05, 7.8524e-06, -6.9593e-07),
    13: (18.199, -1.1684e-02, -1.0072e-03, -1.9544e-04, -1.7027e-05, -2.162e-06, -1.1418e-07, -9.8987e-08),
    14: (-12.691, -1.8336e-02, 1.4056e-03, -1.4962e-04, -6.2497e-06, -5.2309e-07, -4.3422e-07, -2.5098e-07),
    15: (-6.5028, -2.7347e-02, 4.165e-03, -4.7216e-04, 3.0973e-05, -3.5458e-06, -7.2639e-08, 3.3796e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
