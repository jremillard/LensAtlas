"""US8531786B2/table-7: miniature camera lens, 5 elements, 2.93 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.93 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.72304, 0.759, (1.544, 55.9)),  # 1
    (-2.30766, -0.057, None),
    (0.0, 0.153, None),  # 3: stop
    (5.4325, 0.245, (1.65, 21.4)),
    (1.95638, 0.361, None),  # 5
    (-5.3175, 0.307, (1.634, 23.8)),
    (-24.2718, 0.122, None),
    (-4.626, 0.773, (1.544, 55.9)),
    (-0.7042, 0.214, None),
    (11.2161, 0.332, (1.53, 55.8)),  # 10
    (0.7251, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-31.6677, 1.24548e-01, -2.83818e-01, 2.40834e-01, -1.88144e-01, 4.86402e-02, -2.53314e-02),
    2: (-14.4139, -8.33728e-02, -1.39288e-01, 1.32753e-01, 6.48137e-03, -8.08674e-02, 9.99028e-03),
    4: (-5.22091, -6.61497e-03, -1.32288e-01, 8.99122e-02, -3.10314e-01, 8.27201e-01, -3.883e-01),
    5: (-7.75072, -2.73383e-02, -5.16571e-02, -7.20615e-03, -2.67737e-01, 3.71524e-01, -1.46766e-01),
    6: (-1.0, -2.6939e-01, -1.37821e-01, 3.97675e-01, -3.01206e-01, 1.69579e-01, -7.70694e-05),
    7: (-1.0, -1.48112e-01, -7.5065e-02, 1.53121e-01, -4.98822e-02, 5.17079e-02, -8.50233e-03),
    8: (7.83609, 5.89445e-02, 6.307e-02, -2.2074e-01, 2.99179e-01, -1.73208e-01, 3.72027e-02),
    9: (-3.37338, -1.52098e-01, 1.78676e-01, -1.15286e-01, 6.81369e-02, -1.71032e-02, 3.76144e-04),
    10: (-1.0, -7.41607e-02, -5.00992e-02, 4.27537e-02, -6.38496e-03, -2.34084e-03, 5.86079e-04),
    11: (-5.14236, -9.32363e-02, 3.20367e-02, -1.14222e-02, 2.55215e-03, -3.45562e-04, 1.2906e-05),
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
