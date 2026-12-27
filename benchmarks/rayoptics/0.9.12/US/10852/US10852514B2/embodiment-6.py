"""US10852514B2/embodiment-6: miniature camera lens, 5 elements, 3.56 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.56 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.284, None),  # 1: stop
    (1.414, 0.576, (1.545, 56.1)),
    (4.749, 0.053, None),
    (4.901, 0.22, (1.669, 19.4)),
    (2.808, 0.185, None),  # 5
    (0.0, 0.132, None),
    (389.016, 0.496, (1.544, 56)),
    (-38.57, 0.336, None),
    (17.01, 0.412, (1.544, 56)),
    (-2.709, 0.908, None),  # 10
    (-2.354, 0.392, (1.534, 55.9)),
    (3.3, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.123, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.092, 1.3172e-01, -1.5949e-04, -1.1438e-01, 2.6223e-01, -2.4497e-01, 7.108e-02, 0.0, 0.0, 0.0),
    3: (-9.428, -3.1032e-01, 6.0209e-01, -2.3073e-01, -1.0508e+00, 1.7022e+00, -8.2404e-01, 0.0, 0.0, 0.0),
    4: (-52.731, -3.0555e-01, 6.8298e-01, 2.4003e-01, -2.6527e+00, 3.6649e+00, -1.6642e+00, 0.0, 0.0, 0.0),
    5: (-1.3762, -1.0792e-01, 3.9371e-01, 3.8739e-01, -2.4161e+00, 3.5746e+00, -1.757e+00, 0.0, 0.0, 0.0),
    7: (0.0, -1.6354e-01, -3.1366e-02, 5.4903e-01, -1.6367e+00, 1.8573e+00, -6.579e-01, -1.6949e-01, 0.0, 0.0),
    8: (0.0, -1.9172e-01, 8.7678e-02, -1.5347e-01, 6.2609e-02, 1.1701e-01, -1.896e-01, 8.1219e-02, 0.0, 0.0),
    9: (0.0, -6.8286e-02, -1.541e-01, 4.7276e-01, -1.1225e+00, 1.5153e+00, -1.218e+00, 5.7652e-01, -1.4568e-01, 1.4936e-02),
    10: (-15.109, -5.9684e-02, -5.3927e-02, 2.2627e-01, -4.3969e-01, 4.4583e-01, -2.4442e-01, 7.4106e-02, -1.1753e-02, 7.6271e-04),
    11: (-0.99463, -1.5489e-01, 9.2418e-02, -4.307e-02, 2.4821e-02, -9.8148e-03, 2.2727e-03, -3.0325e-04, 2.1788e-05, -6.5546e-07),
    12: (0.0, -1.4685e-01, 7.467e-02, -3.4447e-02, 1.1841e-02, -2.8183e-03, 4.2951e-04, -3.8701e-05, 1.8266e-06, -3.3489e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
