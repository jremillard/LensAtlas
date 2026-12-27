"""US8531786B2/table-19: miniature camera lens, 5 elements, 2.96 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.96 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.5164, 0.4, (1.544, 55.9)),  # 1
    (-2.10114, -0.045, None),
    (0.0, 0.277, None),  # 3: stop
    (9.5299, 0.29, (1.65, 21.4)),
    (1.86712, 0.267, None),  # 5
    (4.3095, 0.411, (1.543, 56.5)),
    (-222.0058, 0.368, None),
    (-3.0267, 0.69, (1.514, 56.8)),
    (-0.72327, 0.13, None),
    (3.7169, 0.44, (1.53, 55.8)),  # 10
    (0.66909, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.181, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (47.9685, -1.64173e-01, -5.43124e-02, -3.54434e-01, 7.95098e-02, 1.03152e+00, -1.97355e+00),
    2: (-6.66867, -7.91033e-02, -1.52212e-01, -5.85099e-02, 1.82446e-01, 2.81019e-01, -1.04946e+00),
    4: (3.0, 1.0253e-01, -2.63808e-01, 3.43161e-01, 3.53869e-01, -2.32687e+00, 2.63142e+00),
    5: (-4.30281, 3.20005e-02, -5.90405e-02, 1.31413e-01, -2.11324e-01, 6.34594e-02, 1.1752e-01),
    6: (-8.58192, -1.20354e-01, -5.01619e-02, 2.50253e-01, -2.5592e-01, 1.19385e-01, 0.0),
    7: (-20.0, -9.17196e-02, -9.95546e-02, 1.37767e-01, -7.45911e-02, 2.56752e-02, 0.0),
    8: (4.45444, 4.46124e-02, 6.65981e-02, -2.15742e-01, 3.07424e-01, -1.70631e-01, 3.58601e-02),
    9: (-3.42382, -1.26749e-01, 1.3366e-01, -1.0766e-01, 7.40354e-02, -1.60621e-02, 5.52373e-05),
    10: (-1.0, -1.4438e-01, 1.64936e-03, 2.14288e-02, -7.18107e-03, -1.31822e-03, 7.22255e-04),
    11: (-4.3564, -9.41956e-02, 3.59961e-02, -1.13323e-02, 1.85296e-03, -1.79998e-04, 7.01791e-06),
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
