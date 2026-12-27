"""US8488259B2/embodiment-6: miniature camera lens, 5 elements, 3.66 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.66 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.58201, 0.558, (1.544, 55.9)),  # 1
    (-34.0205, -0.016, None),
    (0.0, 0.088, None),  # 3: stop
    (-6.8267, 0.25, (1.634, 23.8)),
    (12.022, 0.113, None),  # 5
    (0.0, 0.325, None),
    (17.4224, 0.251, (1.634, 23.8)),
    (5.1631, -0.097, None),
    (0.0, 0.272, None),
    (-3.1234, 1.1, (1.544, 55.9)),  # 10
    (-0.72017, -0.832, None),
    (0.0, 0.49, None),
    (0.0, 0.477, None),
    (-7.078, 0.52, (1.535, 56.3)),
    (0.9521, 0.7, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.475, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.4159, 2.24196e-01, -2.10766e-01, 2.03709e-01, -1.63913e-01, 3.53173e-02, -2.11641e-02),
    2: (-50.0, -2.76654e-02, 3.79862e-02, -2.01048e-01, 4.01105e-01, -5.65373e-01, 3.19794e-01),
    4: (0.65572, 2.49843e-02, 2.98906e-02, 2.54239e-01, -9.6942e-01, 1.4228e+00, -7.00817e-01),
    5: (-100.0, 1.94925e-02, 5.60114e-05, 1.97828e-01, -4.81248e-01, 4.59258e-01, -1.09285e-01),
    7: (-1.0, -3.48565e-01, -2.0046e-01, 2.78118e-01, -4.80653e-01, 3.49891e-01, 0.0),
    8: (-40.1629, -1.79262e-01, -9.24211e-02, 1.40353e-01, -5.22881e-02, 1.83068e-02, 0.0),
    10: (4.6323, 4.87952e-02, 8.22267e-02, -2.18564e-01, 2.9224e-01, -1.70585e-01, 3.77213e-02),
    11: (-3.30281, -1.79299e-01, 1.64501e-01, -1.34551e-01, 7.02856e-02, -1.43067e-02, 5.27624e-04),
    14: (-200.0, -2.31404e-02, -2.72262e-02, 1.23435e-02, -9.92883e-04, -1.59757e-04, 2.07976e-05),
    15: (-7.71612, -5.87909e-02, 1.96166e-02, -7.2e-03, 1.69827e-03, -2.14918e-04, 1.11382e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 14}  # number: front surface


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
