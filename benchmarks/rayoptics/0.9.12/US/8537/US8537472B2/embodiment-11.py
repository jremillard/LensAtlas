"""US8537472B2/embodiment-11: miniature camera lens, 5 elements, 3.56 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.56 / 2.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.7448, 0.374, (1.544, 55.9)),  # 1
    (-8.9765, -0.025, None),
    (0.0, 0.579, None),  # 3: stop
    (-16.5234, 0.445, (1.544, 55.9)),
    (-5.6921, 0.11, None),  # 5
    (-2.04509, 0.332, (1.64, 23.3)),
    (-7.4368, 0.11, None),
    (-12.3449, 1.159, (1.535, 56.3)),
    (-0.87167, 0.05, None),
    (4.1936, 0.652, (1.535, 56.3)),  # 10
    (0.81613, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.453, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.86629, -4.14216e-02, 8.76954e-03, -2.35707e-01, 4.72873e-01, -6.59297e-01, 3.12937e-01),
    2: (-1.0, -6.46588e-02, 1.93973e-03, -6.80948e-01, 2.68364e+00, -4.90529e+00, 3.27789e+00),
    4: (-1.0, -1.54525e-01, -3.1845e-03, -1.69103e-01, 7.73482e-02, -2.51003e-01, 2.31033e-01),
    5: (-1.0, -1.45369e-01, -7.26345e-02, -2.80395e-02, -3.99988e-03, 4.14871e-02, 2.6808e-06),
    6: (-0.635145, -2.22699e-02, -3.52309e-02, -2.71195e-02, 5.05726e-02, 3.22696e-02, -2.6398e-02),
    7: (3.0, -2.73353e-03, 1.50378e-02, -1.83135e-02, 3.98933e-03, -3.53371e-03, 1.87137e-03),
    8: (-1.0, -4.85461e-04, 1.73644e-02, -1.92351e-02, 1.46427e-02, -5.62817e-03, 1.01877e-03),
    9: (-3.43512, -9.00316e-02, 4.0353e-02, -1.17181e-02, 5.29607e-03, -8.72365e-05, -1.84181e-04),
    10: (-1.27247, -7.0305e-02, -2.39576e-02, 2.34705e-02, -6.98602e-03, 1.02045e-04, 1.21897e-04),
    11: (-4.47058, -5.98604e-02, 1.39537e-02, -2.63691e-03, 2.7786e-04, -4.31855e-05, 5.56046e-06),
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
