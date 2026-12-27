"""US10175458B2/embodiment-9: miniature camera lens, 5 elements, 8.6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.6 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.588, None),  # 1: stop
    (2.173, 0.927, (1.545, 56.1)),
    (-18.361, 0.2, None),
    (-3.388, 0.35, (1.639, 23.3)),
    (2.378, 0.163, None),  # 5
    (1.853, 0.795, (1.66, 20.4)),
    (40.696, 0.243, None),
    (-1.831, 0.389, (1.66, 20.4)),
    (-2.999, 0.247, None),
    (3.355, 0.45, (1.544, 56)),  # 10
    (3.645, 4.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.11391, -9.2218e-03, 7.316e-03, -6.3045e-03, 2.2396e-03, -3.8429e-04, 0.0),
    3: (-90.0, 3.3812e-02, 5.4551e-02, -1.0866e-01, 7.5085e-02, -2.411e-02, 2.9944e-03),
    4: (0.54254, 2.1019e-01, -1.5229e-01, 3.6706e-02, 1.8877e-02, -1.3318e-02, 2.2539e-03),
    5: (-0.69401, 7.8241e-02, -8.8424e-02, 2.5318e-02, 1.1983e-02, -5.8691e-03, 9.7001e-05),
    6: (-0.19563, -1.1439e-01, 4.3733e-02, -7.645e-04, -3.3624e-02, 2.7842e-02, -6.3927e-03),
    7: (86.918, -6.1835e-02, -2.1966e-02, 1.2908e-01, -1.5821e-01, 8.4547e-02, -1.6403e-02),
    8: (-0.63684, 1.7764e-01, -6.2465e-02, 6.9917e-02, -1.0146e-01, 6.3968e-02, -1.4556e-02),
    9: (0.25779, 1.2385e-01, 6.8054e-02, -1.3705e-01, 1.0545e-01, -4.371e-02, 8.1961e-03),
    10: (-34.17, -8.9311e-02, 1.2593e-02, -4.3051e-02, 5.5447e-02, -3.3319e-02, 7.5188e-03),
    11: (-49.565, -4.3846e-02, -5.7253e-02, 6.8887e-02, -4.3583e-02, 1.4165e-02, -1.9437e-03),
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
