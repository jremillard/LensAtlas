"""US10324272B2/embodiment-7: miniature camera lens, 7 elements, 5.59 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.59 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.58, None),  # 1: stop
    (1.67, 1.037, (1.544, 55.9)),
    (-186.098, 0.097, None),
    (10.81, 0.22, (1.639, 23.5)),
    (2.563, 0.27, None),  # 5
    (10.819, 0.477, (1.544, 55.9)),
    (6.025, 0.096, None),
    (19.116, 0.702, (1.66, 20.4)),
    (10.177, 0.098, None),
    (7.956, 1.153, (1.514, 56.8)),  # 10
    (-34.844, 0.519, None),
    (53.96, 0.345, (1.514, 56.8)),
    (2.813, 0.1, None),
    (13.418, 0.442, (1.66, 20.4)),
    (20.782, 0.25, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.111, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.093949, 8.7527e-03, -5.3645e-03, 1.3677e-02, -9.3524e-03, 3.4651e-03, 0.0, 0.0),
    3: (-90.0, -6.6993e-04, -1.0546e-03, 1.9013e-01, -3.3489e-01, 2.4123e-01, -6.6194e-02, 0.0),
    4: (-75.26, -1.0114e-01, 1.9562e-01, 1.3836e-01, -5.477e-01, 4.7389e-01, -1.4589e-01, 0.0),
    5: (-6.977, -6.1932e-02, 2.944e-01, -5.5578e-02, -1.3374e-01, 8.7398e-02, 0.0, 0.0),
    6: (-48.689, -4.7422e-02, 7.4904e-02, 1.1669e-01, -2.4026e-01, 1.5472e-01, -4.4155e-02, 0.0),
    7: (14.97, -4.0348e-02, 2.7915e-02, 6.0246e-02, -1.3397e-01, 7.4616e-02, -1.9277e-02, 0.0),
    8: (-89.954, -2.786e-02, 8.1477e-03, 3.849e-03, -3.612e-03, 2.3558e-04, 0.0, 0.0),
    9: (-90.0, -8.5408e-03, -1.3012e-03, 3.1147e-04, 4.5623e-03, 0.0, 0.0, 0.0),
    10: (-77.972, -1.6233e-02, -1.8593e-03, 3.7597e-03, 4.3346e-04, 6.3928e-05, 0.0, 0.0),
    11: (89.163, -4.2063e-02, 4.7163e-03, 8.7914e-04, -1.1836e-04, 0.0, 0.0, 0.0),
    12: (90.0, -1.7301e-01, -3.3749e-02, 7.9972e-02, -3.4759e-02, 3.1569e-03, 1.5548e-03, -3.3018e-04),
    13: (0.14674, -1.8507e-01, 3.7597e-02, 3.1839e-02, -2.7426e-02, 8.8544e-03, -1.3751e-03, 8.5389e-05),
    14: (40.738, -9.4764e-02, 9.1506e-02, -4.9483e-02, 1.3944e-02, -2.3335e-03, 2.2402e-04, -9.4722e-06),
    15: (62.838, -7.5949e-02, 6.5656e-02, -3.2115e-02, 8.0834e-03, -1.1653e-03, 9.2097e-05, -3.0527e-06),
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
