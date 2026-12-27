"""US8335043B2/table-25: miniature camera lens, 6 elements, 6.48 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.48 / 2.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.372896, 1.45, (1.53, 55.8)),  # 1
    (1.863485, 1.035, None),
    (36.566128, 0.646, (1.614, 25.6)),
    (13.28184, 0.199, None),
    (4.949803, 0.797, (1.543, 56.5)),  # 5
    (-11.680493, 0.04, None),
    (0.0, 0.23, None),  # 7: stop
    (7.419913, 1.449, (1.517, 64.2)),
    (-1.780861, 0.083, None),
    (-2.94629, 0.45, (1.583, 30.2)),  # 10
    (5.369251, 0.943, None),
    (3.474534, 0.677, (1.65, 21.4)),
    (2.62148, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.4, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.16031, 2.0422e-02, -8.10236e-03, 9.73522e-04, -4.40335e-05),
    2: (-1.87392, -2.54079e-04, -5.23912e-03, 6.79689e-03, -1.50181e-03),
    3: (73.2838, 4.30155e-02, 3.63783e-03, -1.15248e-03, -1.477e-03),
    4: (89.9991, 4.46201e-02, 1.09999e-02, 1.37326e-04, -6.55166e-03),
    5: (4.3071, 9.22747e-03, 3.55915e-02, -7.16999e-05, 3.12464e-03),
    6: (64.1233, 7.14949e-03, 6.68309e-02, -5.42278e-02, 5.22801e-02),
    10: (0.676343, -1.04681e-01, 1.74568e-02, 1.40302e-02, -3.37468e-03),
    11: (-70.7575, -6.02578e-02, 8.26398e-03, 4.6646e-04, 8.44401e-05),
    12: (-88.7968, -1.86598e-03, 3.99402e-03, -2.11209e-03, 4.14398e-05),
    13: (-71.2362, -5.279e-02, 2.27806e-02, -5.19839e-03, 3.99057e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
