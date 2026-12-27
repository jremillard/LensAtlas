"""US10444471B2/embodiment-11: miniature camera lens, 7 elements, 3.84 mm, f/1.74. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.84 / 1.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.028, None),  # 1: stop
    (10.773, 0.172, (1.619, 23.5)),
    (13.245, 0.102, None),
    (2.31, 0.727, (1.536, 56)),
    (-7.537, 0.093, None),  # 5
    (-18.972, 0.217, (1.645, 19.5)),
    (5.039, 0.421, None),
    (13.808, 0.396, (1.645, 19.5)),
    (10.228, 0.399, None),
    (-11.363, 0.559, (1.536, 56)),  # 10
    (-2.022, 0.02, None),
    (2.462, 0.426, (1.645, 19.5)),
    (1.881, 0.945, None),
    (3.152, 0.343, (1.567, 30.2)),
    (1.361, 0.4, None),  # 15
    (0.0, 0.11, (1.51, 64.2)),
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-90.0, -4.3476e-02, 3.2514e-02, 1.8044e-02, -2.3518e-02, 1.2135e-02, -3.1341e-03, 0.0),
    3: (24.78, -9.6334e-02, 1.3802e-01, -8.2906e-02, 4.0058e-02, -7.4787e-03, -1.2239e-03, 0.0),
    4: (-0.3931, -5.8074e-02, 9.4171e-02, -9.0646e-02, 4.1808e-02, -7.3805e-03, 0.0, 0.0),
    5: (-1.0, -4.2722e-02, -3.6418e-02, 6.9053e-02, -4.922e-02, 2.1758e-02, -4.3843e-03, 0.0),
    6: (-76.089, -4.8582e-02, 3.5629e-02, -1.0936e-02, 3.1687e-02, -1.9746e-02, 3.8e-03, 0.0),
    7: (-66.831, 9.0039e-03, 3.4348e-03, -2.6602e-02, 3.6923e-02, -2.2295e-02, 5.2648e-03, 0.0),
    8: (10.832, -1.3527e-01, 5.1732e-02, -8.8109e-02, 8.5054e-02, -6.9986e-02, 3.957e-02, -8.4269e-03),
    9: (-31.83, -1.1683e-01, 6.1926e-02, -5.2373e-02, 2.2336e-02, -2.3465e-03, 2.4678e-04, 1.2889e-04),
    10: (10.801, -2.0664e-02, 3.6897e-02, -1.8098e-02, -1.348e-03, 1.4198e-03, 0.0, 0.0),
    11: (-1.1808, 1.9062e-02, 2.1988e-02, -2.4093e-02, 1.9126e-02, -1.1273e-02, 3.2006e-03, -3.0622e-04),
    12: (-0.12014, -6.9035e-02, 3.2335e-02, -2.3157e-02, 8.2877e-03, -1.5846e-03, 1.2663e-04, 0.0),
    13: (-1.0208, -1.0752e-01, 6.5865e-02, -3.753e-02, 1.3324e-02, -2.7962e-03, 3.209e-04, -1.5607e-05),
    14: (-1.8692, -2.9222e-01, 1.6105e-01, -6.1555e-02, 1.6046e-02, -2.5995e-03, 2.3901e-04, -9.752e-06),
    15: (-1.1735, -2.9991e-01, 1.827e-01, -7.516e-02, 1.9621e-02, -3.1289e-03, 2.7456e-04, -1.0025e-05),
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
