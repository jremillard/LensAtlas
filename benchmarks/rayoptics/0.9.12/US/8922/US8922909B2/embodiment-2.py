"""US8922909B2/embodiment-2: miniature camera lens, 5 elements, 3.56 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.56 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.225, 0.462, (1.544, 55.9)),  # 1
    (-5.766, -0.037, None),
    (0.0, 0.104, None),  # 3: stop
    (1.946, 0.24, (1.634, 23.8)),
    (1.142, 0.34, None),  # 5
    (-36.661, 0.562, (1.544, 55.9)),
    (-2.299, 0.447, None),
    (-0.617, 0.32, (1.634, 23.8)),
    (-1.051, 0.03, None),
    (1.288, 1.077, (1.535, 55.7)),  # 10
    (2.015, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.454, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.081653, -2.3778e-02, -2.4824e-02, -1.3837e-02, -8.8738e-02, 2.0966e-01, -2.2964e-01, 7.1422e-02),
    2: (3.0, 8.353e-03, 2.1303e-02, -7.1084e-02, -1.6692e-01, 1.2529e-01, 3.8258e-01, -4.1985e-01),
    4: (-15.293, 5.8783e-02, 1.3571e-03, -6.6352e-02, 3.5704e-02, -2.4991e-02, -6.2266e-02, 9.3994e-02),
    5: (-5.0817, 9.8192e-02, 2.968e-02, -4.0958e-01, 1.5179e+00, -2.8963e+00, 2.6734e+00, -9.4575e-01),
    6: (-20.0, -3.9138e-02, 7.836e-03, 2.7004e-02, 1.3182e-02, -9.0889e-04, 1.6702e-01, -1.2946e-01),
    7: (3.092, 3.7574e-02, -1.3289e-01, 4.4631e-01, -6.8889e-01, 6.1427e-01, -2.3058e-01, 4.2667e-02),
    8: (-3.76, -2.4507e-01, 2.724e-01, -4.6102e-02, -4.4372e-02, 9.0807e-03, 2.5005e-02, -1.204e-02),
    9: (-0.75294, 9.7868e-02, 2.8868e-03, 3.4716e-02, -1.3598e-03, -4.5951e-03, -1.5202e-03, 6.9837e-04),
    10: (-14.088, -1.1142e-01, 5.7981e-02, -3.0555e-02, 1.0399e-02, -1.6411e-03, 7.4194e-05, 3.5469e-06),
    11: (-9.8363, -5.1064e-02, 1.285e-02, -4.1512e-03, 5.6347e-04, 6.036e-06, -1.2173e-05, 1.1103e-06),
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
