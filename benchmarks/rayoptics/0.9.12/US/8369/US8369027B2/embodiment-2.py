"""US8369027B2/embodiment-2: miniature camera lens, 5 elements, 2.98 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.98 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.48816, 0.464, (1.544, 55.9)),  # 1
    (-11.7371, -0.003, None),
    (0.0, 0.043, None),  # 3: stop
    (100.0, 0.25, (1.634, 23.8)),
    (4.7733, 0.347, None),  # 5
    (-7.3451, 0.26, (1.634, 23.8)),
    (5.5844, 0.119, None),
    (-4.7535, 0.717, (1.544, 55.9)),
    (-0.62471, 0.228, None),
    (-3.5164, 0.28, (1.544, 55.9)),  # 10
    (0.92915, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.462, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-12.8358, 3.9618e-01, -7.74711e-01, 7.10962e-01, -2.87028e-01, -8.96631e-01, 1.05298e+00, -5.98276e-03),
    2: (99.0, -4.58729e-01, 1.58097e+00, -3.12469e+00, 3.26869e+00, -1.96875e+00, 1.49388e+00, 8.03932e-09),
    4: (-99.0, -4.94364e-01, 2.43974e+00, -4.82449e+00, 4.94838e+00, 1.41467e+00, -4.51671e+00, 2.88069e-09),
    5: (-1.79663, -2.1518e-01, 6.93206e-01, -3.8547e-01, -1.12837e+00, 3.43937e+00, -1.14527e+00, 3.22775e-09),
    6: (32.476, -6.69916e-01, -4.94982e-03, -1.73169e-01, 2.88291e+00, -1.90503e+00, -6.6771e-03, 0.0),
    7: (-38.9145, -5.50585e-01, 6.50135e-01, -7.48054e-01, 9.43783e-01, -3.99774e-01, -5.53017e-03, 0.0),
    8: (-54.012, -3.339e-01, 8.89009e-01, -1.22266e+00, 1.16302e+00, -6.8864e-01, 1.95674e-01, -1.76978e-02),
    9: (-2.81788, -3.16718e-01, 4.06687e-01, -3.89371e-01, 4.44792e-01, -2.25636e-01, 1.73708e-02, 9.40196e-03),
    10: (0.0, -5.611e-02, -1.78692e-03, 3.29201e-02, -4.31605e-02, 3.0665e-02, -9.8195e-03, 1.15431e-03),
    11: (-8.82541, -1.773e-01, 1.23613e-01, -7.24353e-02, 2.61032e-02, -5.29966e-03, 4.57949e-04, 0.0),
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
