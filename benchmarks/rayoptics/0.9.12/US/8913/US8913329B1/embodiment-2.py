"""US8913329B1/embodiment-2: miniature camera lens, 5 elements, 2.95 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.95 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.375, 0.495, (1.544, 55.9)),  # 1
    (7.206, 0.07, None),
    (0.0, 0.13, None),  # 3: stop
    (-4.575, 0.25, (1.514, 56.8)),
    (-5.396, -0.027, None),  # 5
    (0.0, 0.208, None),
    (3.928, 0.25, (1.64, 23.3)),
    (2.516, 0.243, None),
    (-1.389, 0.56, (1.544, 55.9)),
    (-0.7, 0.291, None),  # 10
    (5.015, 0.32, (1.544, 55.9)),
    (0.939, 0.22, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.574, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.115, 4.5299e-01, -7.2019e-01, 8.6906e-01, -5.4858e-01, -1.3081e-01, 1.5632e-01, 0.0),
    2: (12.016, -8.8851e-03, -3.6764e-02, -4.8884e-01, 1.6328e+00, -2.4191e+00, 1.4373e+00, 0.0),
    4: (-67.878, 7.0391e-02, -2.0308e-01, 8.043e-01, -1.8949e+00, 4.5714e+00, -3.2282e+00, 0.0),
    5: (45.244, -1.8098e-02, -3.2462e-01, 1.2177e+00, -9.6576e-01, 1.6192e+00, -1.2809e+00, 0.0),
    7: (6.7395, -9.267e-01, 2.0067e+00, -1.1553e+01, 2.5306e+01, -1.8833e+01, 0.0, 0.0),
    8: (-5.2842, -1.6544e-01, -1.2877e+00, 6.2622e+00, -1.8673e+01, 3.1054e+01, -2.637e+01, 8.8879e+00),
    9: (-18.655, -4.6869e-01, 1.7364e+00, -2.6645e+00, 1.0905e+00, 1.1299e+00, -9.2425e-01, 0.0),
    10: (-3.0435, -4.4107e-01, 8.5297e-01, -1.5773e+00, 1.9889e+00, -1.0666e+00, 1.8489e-01, 0.0),
    11: (-32.928, -2.8149e-01, 2.2641e-01, -1.7408e-01, 8.495e-02, -1.9609e-02, 1.6648e-03, 0.0),
    12: (-6.4036, -2.2058e-01, 1.8051e-01, -1.2289e-01, 4.9276e-02, -1.0773e-02, 9.801e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
