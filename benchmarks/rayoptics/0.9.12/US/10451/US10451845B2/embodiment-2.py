"""US10451845B2/embodiment-2: miniature camera lens, 7 elements, 4.477 mm, f/1.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.477 / 1.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.441, None),  # 1: stop
    (1.754, 0.593, (1.544, 56)),
    (4.917, 0.122, None),
    (5.035, 0.309, (1.544, 56)),
    (5.439, 0.023, None),  # 5
    (4.899, 0.257, (2.002, 20.7)),
    (3.388, 0.215, None),
    (8.676, 0.335, (1.756, 45.7)),
    (48.235, 0.392, None),
    (-8.16, 0.31, (1.635, 24)),  # 10
    (-22.838, 0.289, None),
    (5.155, 0.872, (1.544, 56)),
    (-3.208, 0.357, None),
    (-9.029835739, 0.311, (1.535, 56)),
    (1.578579976, 0.5, None),  # 15
    (0.0, 0.21, (1.516, 64.16)),
    (0.0, 0.186, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.33207, 6.1288e-04, 1.3088e-02, -3.2739e-02, 4.466e-02, -3.4989e-02, 1.4086e-02, -2.2774e-03),
    3: (-7.0911, -1.2319e-02, 1.187e-02, -6.8057e-03, 3.2052e-03, 0.0, 0.0, 0.0),
    4: (4.9557, -1.4778e-02, 2.1729e-02, -1.0061e-02, 1.1672e-03, 0.0, 0.0, 0.0),
    5: (12.776, -1.4642e-01, 3.011e-01, -5.3028e-01, 5.3803e-01, -3.1972e-01, 1.0177e-01, -1.2904e-02),
    6: (12.513, -1.1719e-01, 2.0304e-01, -3.4778e-01, 3.8624e-01, -2.5124e-01, 9.042e-02, -1.4016e-02),
    7: (7.0041, -4.0148e-02, 4.3789e-02, -4.5281e-02, 2.3998e-02, 3.7006e-02, -5.124e-02, 1.9097e-02),
    8: (26.651, -2.2301e-02, 2.227e-04, -2.846e-02, -2.0805e-02, 8.8784e-02, -9.4797e-02, 3.5266e-02),
    9: (-95.289, -1.788e-02, -1.9975e-02, 4.2213e-02, -1.2105e-01, 1.3826e-01, -8.2438e-02, 2.0189e-02),
    10: (-0.57617, -9.7192e-02, -4.5097e-02, 1.9789e-01, -3.235e-01, 2.7644e-01, -1.2279e-01, 2.2021e-02),
    11: (-89.516, -1.1831e-01, -6.0057e-02, 1.81e-01, -1.988e-01, 1.2135e-01, -3.7168e-02, 4.4086e-03),
    12: (2.1421, -1.7728e-03, -9.2592e-02, 8.862e-02, -5.5335e-02, 2.0833e-02, -4.3003e-03, 3.6959e-04),
    13: (-28.759, 6.5993e-02, -5.9489e-02, 2.7876e-02, -8.9965e-03, 1.8339e-03, -2.1226e-04, 1.0531e-05),
    14: (5.0462, -1.6222e-01, 8.0434e-02, -2.0068e-02, 3.0805e-03, -2.9137e-04, 1.5618e-05, -3.6287e-07),
    15: (-10.476, -9.2764e-02, 3.9069e-02, -1.0676e-02, 1.7615e-03, -1.678e-04, 8.4521e-06, -1.7224e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
