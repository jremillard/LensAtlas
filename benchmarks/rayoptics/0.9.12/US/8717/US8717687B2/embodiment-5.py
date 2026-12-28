"""US8717687B2/embodiment-5: miniature camera lens, 5 elements, 2.9 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.9 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.173, None),  # 1: stop
    (1.72517, 0.559, (1.544, 55.9)),
    (-79.3845, 0.181, None),
    (45.5565, 0.23, (1.64, 23.3)),
    (2.39867, 0.163, None),  # 5
    (2.96441, 0.521, (1.544, 55.9)),
    (-187.2226, -0.145, None),
    (0.0, 0.44, None),
    (-3.6319, 0.536, (1.544, 55.9)),
    (-0.71594, 0.05, None),  # 10
    (-5.1568, 0.613, (1.544, 55.9)),
    (0.86743, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.588454, -3.72922e-02, 1.16421e-01, -4.89092e-01, 6.96087e-01, -4.01418e-01, -1.04086e-01, 8.3602e-04),
    3: (-1.0, -4.34689e-02, -1.45856e-01, 1.96419e-01, -5.4858e-01, 7.4625e-01, -8.59676e-01, 4.67095e-01),
    4: (10.0, -2.42338e-01, 1.52322e-01, -4.6448e-01, 8.91516e-01, -1.40142e+00, 9.04333e-01, 4.48389e-03),
    5: (-9.18208, -1.6895e-01, 2.29567e-01, -3.2104e-01, 2.08766e-01, -5.15254e-02, -5.30798e-02, 3.82126e-02),
    6: (-60.53, 1.15704e-01, -2.6761e-01, 2.00361e-01, -2.74508e-02, -7.9805e-02, -8.38114e-03, 2.02454e-02),
    7: (-1.0, -1.92444e-01, 4.65231e-01, -7.97091e-01, 5.11173e-01, -1.21986e-02, -1.98598e-01, 8.54452e-02),
    9: (3.48637, -3.16943e-01, 6.09519e-01, -5.35566e-01, 1.84257e-01, -4.80757e-02, -1.39724e-02, 1.04694e-02),
    10: (-3.27542, -2.31577e-01, 2.41338e-01, -3.04666e-02, -3.96223e-02, 7.5508e-03, 1.55473e-03, 1.24712e-03),
    11: (-1.0, 1.77846e-02, -8.09759e-02, 4.74353e-02, -1.49073e-02, 3.04018e-03, -8.615e-04, 2.78319e-04),
    12: (-6.05468, -8.62843e-02, 3.88939e-02, -1.37532e-02, 2.50448e-03, -2.70144e-04, 1.50657e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
