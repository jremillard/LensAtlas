"""US8451545B2/embodiment-7: miniature camera lens, 5 elements, 4.2 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.2 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.70067, 0.516, (1.544, 55.9)),  # 1
    (10.6808, 0.05, None),
    (0.0, 0.064, None),  # 3: stop
    (2.9799, 0.25, (1.634, 23.8)),
    (1.70863, 0.513, None),  # 5
    (-39.2134, 0.401, (1.544, 55.9)),
    (-7.6905, 0.558, None),
    (-9.9643, 0.833, (1.544, 55.9)),
    (-0.84992, 0.228, None),
    (-1.44245, 0.28, (1.544, 55.9)),  # 10
    (1.69859, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.558, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.838613, -1.43412e-02, -1.403e-03, 3.72223e-02, -8.58912e-02, 7.3063e-02, -6.77788e-03),
    2: (-30.5112, -5.60888e-02, 1.11809e-01, 7.9369e-02, -1.95881e-01, -4.32284e-01, 8.63941e-01),
    4: (-0.0480408, -2.09727e-01, 3.08044e-01, -1.62791e-01, -3.40311e-01, 4.45844e-01, -4.62315e-02),
    5: (1.97799, -2.02496e-01, 2.06654e-01, -2.44818e-01, 7.25977e-02, -1.88031e-02, 2.34562e-02),
    6: (240.506, -7.56867e-02, 6.60201e-03, 5.55997e-02, -3.25325e-02, 2.0038e-02, -4.6046e-03),
    7: (6.36991, -8.52244e-02, 1.58712e-02, -7.58848e-03, 1.21813e-02, 5.95033e-04, 5.57775e-05),
    8: (18.9992, -9.06096e-02, 2.60126e-02, -1.72042e-02, 1.10776e-03, 9.73596e-04, -2.66096e-04),
    9: (-3.53695, -7.76829e-02, 3.21903e-02, -1.20811e-02, 9.08862e-04, 5.18028e-04, -1.72111e-05),
    10: (-9.95677, -3.87547e-02, 3.07689e-03, 1.70863e-03, -2.13987e-04, 8.87147e-06, -1.5946e-06),
    11: (-14.936, -4.05138e-02, 5.30551e-03, -8.19341e-04, 2.77001e-05, 5.35976e-06, -2.8041e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
