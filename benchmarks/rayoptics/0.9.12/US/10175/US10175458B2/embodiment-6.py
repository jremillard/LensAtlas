"""US10175458B2/embodiment-6: miniature camera lens, 5 elements, 8.81 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.81 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 4.6, (1.517, 64.2)),  # 1
    (0.0, 1.017, None),
    (0.0, -0.517, None),  # 3: stop
    (2.298, 1.02, (1.545, 56.1)),
    (8.055, 0.45, None),  # 5
    (-4.096, 0.4, (1.639, 23.3)),
    (-22.191, 0.067, None),
    (1.646, 0.473, (1.544, 56)),
    (1.822, 0.316, None),
    (-3.742, 0.518, (1.66, 20.4)),  # 10
    (-2.36, 0.406, None),
    (-2.603, 0.4, (1.639, 23.3)),
    (-7.3, 0.2, None),
    (0.0, 4.6, (1.517, 64.2)),
    (0.0, 0.4, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.581, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -5.2966e-03, -1.5905e-03, 2.1775e-04, -6.6689e-04, 1.2767e-04, 0.0),
    5: (0.0, -2.1319e-02, 2.1096e-03, -7.9169e-03, 4.71e-03, -7.493e-04, 0.0),
    6: (0.0, 1.7553e-01, -1.236e-01, 5.0154e-02, -7.3018e-03, -5.1729e-05, 0.0),
    7: (0.0, 1.9749e-01, -7.7241e-02, -1.3346e-02, 4.0681e-02, -1.2358e-02, 0.0),
    8: (0.0, -1.1079e-01, 3.366e-02, -6.7299e-02, 4.6094e-02, -1.0239e-02, 2.7123e-04),
    9: (0.0, -1.3521e-01, 8.3895e-02, -9.0967e-02, 4.7582e-02, -1.2512e-02, 2.2406e-03),
    10: (0.0, 1.0374e-01, -2.3483e-02, 3.6751e-02, -4.3945e-02, 2.5348e-02, -4.9892e-03),
    11: (0.0, 9.0939e-02, -3.6896e-02, 3.6651e-02, -3.1727e-02, 1.9533e-02, -4.0623e-03),
    12: (0.0, -1.5524e-02, -4.6331e-02, 3.5008e-02, -2.0768e-02, 1.0514e-02, -1.6624e-03),
    13: (0.0, -3.2493e-02, -4.6276e-03, 8.2684e-03, -3.0145e-03, 8.0577e-04, -1.0171e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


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
