"""US8743483B2/embodiment-6: miniature camera lens, 6 elements, 3.69 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.69 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.172, None),  # 1: stop
    (1.542, 0.25, (1.64, 23.3)),
    (1.205, 0.046, None),
    (1.446, 0.558, (1.544, 55.9)),
    (-146.033, 0.28, None),  # 5
    (0.0, 0.27, None),
    (-2.685, 0.281, (1.64, 23.3)),
    (-6.293, 0.223, None),
    (2.473, 0.284, (1.64, 23.3)),
    (2.733, 0.348, None),  # 10
    (4.147, 0.418, (1.544, 55.9)),
    (-2.379, 0.05, None),
    (1.69, 0.32, (1.544, 55.9)),
    (0.714, 0.4, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.668, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.8242, -3.7754e-02, -3.4497e-03, -3.2383e-02, -4.5201e-02, 6.928e-02, -2.9405e-02),
    3: (-1.0, -1.0193e-01, -3.1541e-02, 2.5584e-02, -1.7303e-01, 1.5849e-01, -3.7791e-02),
    4: (-1.3142, -1.3633e-02, 4.1536e-02, -8.1091e-02, 9.315e-02, -1.5301e-02, 0.0),
    5: (-100.0, -4.4358e-02, 2.119e-02, -7.3875e-02, 2.3864e-01, -1.1594e-01, 0.0),
    7: (3.197, -1.3933e-01, -1.3911e-02, -9.0847e-02, 6.8453e-01, -5.8018e-01, 1.0979e-01),
    8: (11.216, -1.1506e-01, -1.5916e-01, 2.8e-01, -5.1944e-02, 1.1049e-02, -1.8958e-02),
    9: (1.56, -1.6503e-02, -1.83e-01, 1.3902e-01, -6.2202e-02, 1.6976e-02, -2.6211e-03),
    10: (-18.071, 5.4688e-02, -1.3463e-01, 7.1237e-02, -1.7642e-02, 1.6708e-03, 2.3021e-05),
    11: (-22.576, 1.5201e-01, -2.3241e-01, 1.0533e-01, -2.3561e-02, 2.2311e-03, 0.0),
    12: (0.03069, 5.1852e-01, -5.7555e-01, 3.083e-01, -8.4898e-02, 1.1478e-02, -5.9989e-04),
    13: (-22.077, -1.6367e-01, -3.5221e-02, 8.4401e-02, -3.4078e-02, 5.6601e-03, -3.4669e-04),
    14: (-4.8606, -2.0309e-01, 1.1159e-01, -3.6108e-02, 6.313e-03, -5.4519e-04, 1.6949e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
