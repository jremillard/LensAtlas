"""US10613297B2/embodiment-8: miniature camera lens, 6 elements, 4.33 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.33 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.426, None),  # 1: stop
    (1.848, 0.738, (1.545, 56.1)),
    (8.415, 0.058, None),
    (9.461, 0.24, (1.66, 20.4)),
    (4.367, 0.203, None),  # 5
    (0.0, 0.187, None),
    (11.28, 0.673, (1.66, 20.4)),
    (11.553, 0.139, None),
    (-3.958, 0.775, (1.544, 56)),
    (-1.786, 0.05, None),  # 10
    (2.914, 0.372, (1.66, 20.4)),
    (2.334, 0.642, None),
    (3.526, 0.38, (1.544, 56)),
    (1.488, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.065052, -2.5516e-03, 1.0577e-03, 1.9692e-03, -1.3607e-02, 1.3231e-02, -5.6575e-03, 0.0),
    3: (-77.344, -1.1621e-01, 1.5584e-01, -3.8191e-02, -7.8799e-02, 5.7178e-02, -1.2269e-02, 0.0),
    4: (-58.57, -1.745e-01, 3.0675e-01, -1.6444e-01, -2.034e-02, 5.5408e-02, -1.4416e-02, 0.0),
    5: (-23.37, -6.5122e-02, 1.9518e-01, -2.0803e-01, 1.8595e-01, -1.205e-01, 4.248e-02, 0.0),
    7: (-15.54, -1.0615e-01, 2.6041e-02, -7.5813e-02, 6.1525e-02, -8.5743e-03, -3.239e-02, 2.0176e-02),
    8: (-11.686, -5.0526e-02, -2.5498e-02, 3.8512e-02, -4.3106e-02, 2.9108e-02, -1.0455e-02, 1.7213e-03),
    9: (-2.7582, 2.8184e-02, -3.2613e-02, 4.3592e-02, -2.1285e-02, 5.1854e-03, -5.7246e-04, 0.0),
    10: (-1.5672, -2.8072e-02, 2.8143e-02, -2.1728e-02, 1.9173e-02, -6.228e-03, 6.1676e-04, 1.3154e-05),
    11: (0.63243, -9.8273e-02, 8.6602e-03, -2.6327e-03, 8.5939e-04, -9.9411e-04, 2.2584e-04, 0.0),
    12: (-0.91983, -9.3844e-02, 1.3072e-02, 2.8684e-03, -3.5064e-03, 1.1376e-03, -1.5796e-04, 8.135e-06),
    13: (-8.4305, -2.7869e-01, 1.4299e-01, -5.3328e-02, 1.4423e-02, -2.4113e-03, 2.1757e-04, -8.0844e-06),
    14: (-6.8013, -1.3564e-01, 6.0282e-02, -1.991e-02, 4.279e-03, -5.5042e-04, 3.7826e-05, -1.0466e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
