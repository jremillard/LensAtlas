"""US9195030B2/embodiment-2: miniature camera lens, 6 elements, 4.56 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.56 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.389, None),  # 1: stop
    (1.826, 0.405, (1.57, 55)),
    (2.111, 0.265, None),
    (2.11, 0.426, (1.57, 55)),
    (4.965, 0.147, None),  # 5
    (-42.126, 0.337, (1.57, 55)),
    (-3.022, 0.139, None),
    (-1.684, 0.95, (1.634, 23.8)),
    (-5.737, 0.1, None),
    (0.0, 0.108, None),  # 10
    (2.332, 0.702, (1.57, 55)),
    (5.083, 1.088, None),
    (-88.865, 0.38, (1.57, 55)),
    (2.91, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),  # 15
    (0.0, 0.17, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0199, -3.106e-02, -3.9546e-02, 1.4344e-01, -2.4413e-01, 1.8452e-01, -5.6147e-02, 0.0),
    3: (1.762, -8.7636e-02, 1.4706e-02, 1.48e-02, -8.1791e-02, 8.0549e-02, -3.6884e-02, 0.0),
    4: (-5.7477, -1.1602e-02, -3.0102e-02, -7.9607e-02, 1.3782e-01, -1.4968e-01, 5.0279e-02, 0.0),
    5: (-22.54, -3.9747e-02, -1.6955e-01, 1.6231e-01, -2.3068e-01, 1.9594e-01, -5.5149e-02, 0.0),
    6: (-1.0, -6.0692e-02, -6.0499e-02, -1.2476e-01, 1.8222e-01, -2.3536e-02, -1.9976e-02, 0.0),
    7: (-6.9286, -4.2016e-02, -6.8799e-02, -6.6592e-04, 1.3482e-01, -1.1294e-01, 2.9523e-02, 0.0),
    8: (-0.62799, 6.2454e-02, -1.0901e-01, 1.8206e-01, -1.4656e-01, 6.5998e-02, -1.2241e-02, 0.0),
    9: (-1.3294, -7.3244e-02, 1.0907e-01, -7.7046e-02, 4.0508e-02, -1.1477e-02, 1.2498e-03, 0.0),
    11: (-15.541, -2.0967e-03, -1.5486e-02, 9.2261e-03, -2.3923e-03, 1.6788e-04, 3.4689e-05, -5.2772e-06),
    12: (-50.0, 2.2419e-02, -2.6815e-02, 1.2095e-02, -3.0051e-03, 4.1043e-04, -2.8459e-05, 7.0816e-07),
    13: (-1.0, -1.3891e-01, 7.1585e-02, -2.6643e-02, 6.2698e-03, -8.5696e-04, 6.1605e-05, -1.7766e-06),
    14: (-15.485, -7.4066e-02, 3.2588e-02, -1.03e-02, 2.042e-03, -2.5231e-04, 1.7453e-05, -5.0544e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13}  # number: front surface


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
