"""US10942335B2/embodiment-1: wide-angle lens, 7 elements, 3.61 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.61 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.339, 0.455, (1.545, 56.1)),  # 1
    (4.247, 0.15, None),
    (0.0, 0.125, None),  # 3: stop
    (-19.765, 0.555, (1.544, 56)),
    (-2.008, -0.304, None),  # 5
    (0.0, 0.334, None),
    (-12.018, 0.25, (1.584, 28.2)),
    (5.606, 0.213, None),
    (-32.838, 0.43, (1.544, 56)),
    (-65.902, 0.325, None),  # 10
    (-1.537, 0.833, (1.544, 56)),
    (-1.182, 0.03, None),
    (39.445, 0.412, (1.669, 19.4)),
    (3.705, 0.03, None),
    (1.511, 1.168, (1.534, 55.9)),  # 15
    (1.508, 0.8, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.011056, 1.4786e-02, -7.1201e-02, 1.3646e-01, -1.483e-01, 6.1978e-02, -6.5592e-03, 0.0, 0.0, 0.0),
    2: (15.736, -5.8959e-02, 1.431e-01, -6.1462e-01, 1.0504e+00, -9.6278e-01, 3.6159e-01, 0.0, 0.0, 0.0),
    4: (90.0, -7.5455e-02, 2.6462e-01, -1.2994e+00, 2.9687e+00, -3.5525e+00, 1.6727e+00, 0.0, 0.0, 0.0),
    5: (-38.142, -4.604e-01, 1.092e+00, -2.6083e+00, 3.647e+00, -2.762e+00, 8.5484e-01, 0.0, 0.0, 0.0),
    7: (-0.40412, -5.9078e-03, -2.6285e-01, 6.4917e-01, -1.6789e+00, 2.3171e+00, -1.6227e+00, 4.4627e-01, 0.0, 0.0),
    8: (-78.0, -2.2883e-02, 5.3526e-02, -1.2369e-01, 9.1615e-02, -2.0745e-02, -3.5424e-03, 1.4119e-03, 0.0, 0.0),
    9: (83.996, -1.0473e-01, 1.3109e-01, -3.7126e-01, 4.6373e-01, -2.6036e-01, 6.8414e-02, -6.8962e-03, 0.0, 0.0),
    10: (90.0, -5.5157e-02, 1.5559e-01, -2.339e-01, 1.8846e-01, -8.7989e-02, 2.1092e-02, -1.9604e-03, 0.0, 0.0),
    11: (-7.8272, -3.1922e-01, 5.7672e-01, -4.9031e-01, 2.8439e-01, -1.2505e-01, 3.6997e-02, -5.9179e-03, 2.9823e-04, 1.7908e-05),
    12: (-1.5552, -5.6854e-02, 3.1419e-02, -1.4619e-02, 6.8174e-03, -2.631e-03, 1.3901e-03, -4.8741e-04, 7.9052e-05, -4.6799e-06),
    13: (72.436, 1.8287e-01, -1.4384e-01, 5.8785e-02, -1.4603e-02, 2.2302e-03, -2.0911e-04, 1.1274e-05, -2.6067e-07, -1.0309e-09),
    14: (-22.273, 2.0247e-01, -1.6392e-01, 6.904e-02, -1.804e-02, 3.0245e-03, -3.2504e-04, 2.1578e-05, -8.0273e-07, 1.2761e-08),
    15: (-0.96117, -9.6915e-02, 2.5896e-02, -7.9184e-03, 1.7855e-03, -2.4941e-04, 2.1062e-05, -1.0505e-06, 2.8539e-08, -3.2609e-10),
    16: (-2.5631, -7.876e-02, 3.1067e-02, -7.763e-03, 1.2245e-03, -1.2405e-04, 8.1003e-06, -3.3071e-07, 7.6736e-09, -7.699e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
