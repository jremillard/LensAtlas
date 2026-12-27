"""US8947790B2/embodiment-8: miniature camera lens, 5 elements, 3.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.5 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.288, None),  # 1: stop
    (1.503, 0.402, (1.544, 55.9)),
    (2.608, 0.13, None),
    (2.041, 0.241, (1.64, 23.3)),
    (2.154, 0.45, None),  # 5
    (-5.425, 0.37, (1.544, 55.9)),
    (-2.858, 0.55, None),
    (-34.039, 0.335, (1.614, 25.6)),
    (15.875, 0.115, None),
    (1.58, 0.806, (1.544, 55.9)),  # 10
    (1.248, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.285, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.043274, -2.0343e-02, 1.0873e-01, -2.1607e-01, 3.288e-01, -2.2744e-01, 2.397e-02, 5.6346e-02),
    3: (-19.814, -3.3188e-02, -1.5106e-01, 7.2642e-01, -1.3745e+00, 1.2733e+00, -4.3679e-01, 2.9635e-04),
    4: (-0.73261, -2.7565e-01, -1.001e-01, 6.7924e-01, -1.1167e+00, 1.0051e+00, -3.836e-01, -2.4039e-02),
    5: (-2.2559, -1.2137e-01, -9.2568e-02, 2.9793e-01, -1.723e-02, -2.9019e-01, 2.1726e-01, -1.7098e-10),
    6: (-14.007, -1.0482e-01, -2.1701e-01, -2.0038e-01, 2.0858e+00, -5.0415e+00, 5.2714e+00, -1.913e+00),
    7: (-3.6637, -9.4905e-02, -7.3743e-02, -5.8281e-01, 1.9119e+00, -2.6606e+00, 1.7493e+00, -4.0712e-01),
    8: (-30.0, 3.4597e-01, -6.0658e-01, 5.7503e-01, -3.9187e-01, 1.5651e-01, -3.0552e-02, 1.9696e-03),
    9: (-30.0, 1.5307e-01, -1.7931e-01, 9.0775e-02, -3.8196e-02, 1.2246e-02, -2.165e-03, 1.4997e-04),
    10: (-2.9153, -3.3573e-01, 2.0217e-01, -7.2026e-02, 1.6714e-02, -2.431e-03, 1.9964e-04, -7.0633e-06),
    11: (-3.6926, -1.501e-01, 8.5286e-02, -3.8385e-02, 1.1312e-02, -1.9639e-03, 1.7937e-04, -6.6242e-06),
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
