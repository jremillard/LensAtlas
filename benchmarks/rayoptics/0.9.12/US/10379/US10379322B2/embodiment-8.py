"""US10379322B2/embodiment-8: miniature camera lens, 5 elements, 9.06 mm, f/2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 9.06 / 2.77

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.489, None),  # 1: stop
    (2.759, 0.8, (1.545, 56)),
    (16.977, 0.283, None),
    (-7.357, 0.297, (1.614, 26)),
    (2.897, 0.282, None),  # 5
    (0.0, 0.132, None),
    (3.127, 0.726, (1.639, 23.5)),
    (-7.997, 0.04, None),
    (34.124, 0.649, (1.544, 56)),
    (-2.742, 0.04, None),  # 10
    (-153.846, 0.518, (1.584, 28.2)),
    (1.73, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2, None),
    (0.0, 5.0, (1.517, 64.2)),  # 15
    (0.0, 1.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30107, 2.6963e-03, 2.8908e-03, -3.1588e-03, 1.2513e-03, -2.8332e-04, 0.0, 0.0),
    3: (49.105, 6.8466e-03, -1.2867e-03, 1.6059e-03, -1.6728e-03, 2.3817e-04, 0.0, 0.0),
    4: (-98.738, -1.1635e-01, 1.4017e-01, -8.1544e-02, 2.6777e-02, -4.7155e-03, 3.4408e-04, 0.0),
    5: (-10.433, -1.229e-01, 1.305e-01, -5.3881e-02, 5.9499e-03, 3.1071e-03, -1.0642e-03, 8.3281e-05),
    7: (-4.1798, -4.9279e-02, -1.8425e-03, 2.471e-02, -1.5822e-02, 4.2806e-03, -5.4174e-04, 2.3783e-05),
    8: (-98.46, 3.5837e-02, -1.1995e-01, 1.2526e-01, -6.8626e-02, 2.0543e-02, -3.2975e-03, 2.3136e-04),
    9: (-90.208, 7.4994e-02, -1.484e-01, 1.409e-01, -6.7682e-02, 1.7171e-02, -2.308e-03, 1.3562e-04),
    10: (-26.294, 1.0424e-02, -7.5498e-02, 1.0404e-01, -6.2587e-02, 1.9785e-02, -3.4864e-03, 2.7602e-04),
    11: (90.0, 4.9873e-02, -1.7315e-01, 2.2362e-01, -1.5612e-01, 5.9353e-02, -1.1604e-02, 8.9863e-04),
    12: (-9.6394, 8.9901e-02, -1.4447e-01, 1.5129e-01, -1.0393e-01, 4.2802e-02, -9.4088e-03, 8.386e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
