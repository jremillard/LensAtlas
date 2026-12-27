"""US9268116B2/embodiment-4: miniature camera lens, 6 elements, 3.79 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.79 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.274, None),  # 1: stop
    (1.615, 0.575, (1.565, 58)),
    (14.803, 0.096, None),
    (-4.194, 0.23, (1.634, 23.8)),
    (-100.0, 0.256, None),  # 5
    (2.592, 0.245, (1.544, 55.9)),
    (2.29, 0.277, None),
    (8.593, 0.354, (1.544, 55.9)),
    (6.812, 0.237, None),
    (-10.727, 0.585, (1.544, 55.9)),  # 10
    (-1.145, 0.152, None),
    (-41.781, 0.66, (1.535, 55.7)),
    (1.224, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.43, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.876, 2.8682e-01, -3.7524e-01, 5.0885e-01, -5.0819e-01, 3.0355e-01, -1.07e-01),
    3: (-1.0, -6.196e-02, -6.6124e-02, 2.8877e-01, -6.0227e-01, 5.5615e-01, -2.0041e-01),
    4: (-0.18822, 1.6341e-02, 4.7673e-02, 1.5195e-01, -4.873e-01, 5.6098e-01, -2.0814e-01),
    5: (-13.24, 3.08e-02, 1.4122e-01, -5.786e-02, -1.3876e-01, 2.7058e-01, -9.8183e-02),
    6: (2.4825, -2.2217e-01, 4.3136e-02, -1.8227e-01, 2.163e-01, -2.1944e-01, 1.2937e-01),
    7: (2.6391, -1.7218e-01, 2.465e-03, -3.552e-02, 5.5357e-03, -5.2411e-03, 3.7677e-03),
    8: (0.0, -1.3247e-01, -1.5267e-02, 9.1366e-02, -4.9318e-02, -6.5058e-04, 4.9024e-03),
    9: (-1.0, -1.057e-01, -5.8115e-02, -3.3875e-02, 5.8888e-02, -7.4415e-03, -2.2004e-03),
    10: (-28.451, 9.7755e-02, -5.7472e-03, -1.4004e-01, 1.2629e-01, -4.6134e-02, 6.2138e-03),
    11: (-5.1954, -7.2992e-02, 1.6648e-01, -1.0147e-01, 3.1356e-02, -5.1244e-03, 3.249e-04),
    12: (0.0, -1.1293e-01, -5.8592e-04, 2.6943e-02, -8.1368e-03, 7.1304e-04, 8.0095e-07),
    13: (-6.8459, -8.0499e-02, 3.0927e-02, -9.354e-03, 1.7534e-03, -1.9053e-04, 9.2052e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
