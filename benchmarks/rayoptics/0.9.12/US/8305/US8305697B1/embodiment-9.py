"""US8305697B1/embodiment-9: miniature camera lens, 5 elements, 4.29 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.29 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (1.67015, 0.79, (1.544, 55.9)),
    (-15.4042, 0.045, None),
    (100.0, 0.303, (1.634, 23.8)),
    (3.0242, 0.49, None),  # 5
    (-51.9858, 0.327, (1.634, 23.8)),
    (46.0082, 0.295, None),
    (-2.79828, 0.865, (1.544, 55.9)),
    (-0.84927, 0.306, None),
    (-3.8864, 0.355, (1.544, 55.9)),  # 10
    (1.40071, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.612, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.75122, 2.02762e-01, -1.81904e-01, 1.41092e-01, -3.23979e-02, -5.21945e-02, 2.32001e-02),
    3: (1.15569, -2.12635e-02, 6.27588e-02, -2.03616e-01, 2.85137e-01, -2.69938e-01, 7.69446e-02),
    4: (90.0, -1.55691e-02, 1.58889e-02, 2.37429e-01, -6.58106e-01, 6.78827e-01, -2.84876e-01),
    5: (3.61095, -3.43223e-02, 4.43234e-02, 1.41576e-01, -3.43372e-01, 3.36794e-01, -1.167e-01),
    6: (90.0, -1.76515e-01, -1.56581e-01, 2.4963e-01, -2.15516e-01, 9.10668e-02, 0.0),
    7: (-71.6403, -1.09958e-01, -9.98126e-02, 1.20811e-01, -4.93236e-02, 1.0801e-02, 0.0),
    8: (2.97629, 1.05504e-03, 8.30786e-02, -1.74977e-01, 1.9586e-01, -9.57501e-02, 1.79023e-02),
    9: (-3.17884, -1.23063e-01, 1.13712e-01, -8.6571e-02, 4.35265e-02, -9.72237e-03, 6.82434e-04),
    10: (-44.2392, -1.67196e-02, -2.01577e-02, 8.49463e-03, -5.71669e-04, -1.18144e-04, 1.39048e-05),
    11: (-11.0237, -5.04612e-02, 1.20365e-02, -3.87579e-03, 9.478e-04, -1.32528e-04, 7.85591e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
