"""US10310227B2/embodiment-7: miniature camera lens, 7 elements, 4.22 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.22 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4, None),  # 1: stop
    (2.123, 0.598, (1.545, 56)),
    (5.106, 0.03, None),
    (2.597, 0.23, (1.66, 20.4)),
    (1.676, 0.16, None),  # 5
    (2.529, 0.597, (1.544, 55.9)),
    (23.939, 0.359, None),
    (19.422, 0.28, (1.66, 20.4)),
    (28.878, -0.15, None),
    (0.0, 0.532, None),  # 10
    (-4.31, 0.458, (1.544, 55.9)),
    (-1.911, 0.05, None),
    (5.677, 0.398, (1.66, 20.4)),
    (3.526, 0.397, None),
    (4.166, 0.32, (1.544, 55.9)),  # 15
    (1.442, 0.15, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0039375, -5.1106e-04, -9.4003e-03, 1.6369e-03, -2.1212e-03, 3.0256e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-46.348, 5.6094e-02, -8.0936e-02, 4.8519e-02, -1.6473e-02, 1.9837e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.93756, -8.5483e-02, 5.0256e-02, -4.6751e-02, 3.9952e-02, -1.6662e-02, 2.5021e-03, 0.0, 0.0, 0.0),
    5: (-0.72043, -1.3489e-01, 1.1764e-01, -8.8916e-02, 4.4177e-02, -1.077e-02, 9.973e-04, 0.0, 0.0, 0.0),
    6: (-15.599, 7.9114e-02, -8.1557e-02, 9.1603e-02, -8.0845e-02, 3.9663e-02, -7.4806e-03, 0.0, 0.0, 0.0),
    7: (-1.4893, -3.1653e-02, 1.5753e-03, -2.9039e-03, -2.4411e-04, -1.8758e-04, 1.0607e-04, 0.0, 0.0, 0.0),
    8: (-90.0, -1.1296e-01, 2.474e-02, -1.0206e-01, 1.348e-01, -8.3328e-02, 2.3937e-02, -2.3326e-03, 0.0, 0.0),
    9: (-90.0, -9.4351e-02, 3.6894e-02, -1.2805e-01, 1.4056e-01, -6.8158e-02, 1.0638e-02, 2.138e-03, -6.3511e-04, 0.0),
    11: (-19.979, -4.4753e-02, 3.7501e-01, -1.0974e+00, 1.6973e+00, -1.6601e+00, 1.019e+00, -3.7678e-01, 7.5603e-02, -6.2369e-03),
    12: (-12.059, -3.11e-02, 7.4869e-02, -2.343e-01, 3.2495e-01, -2.5975e-01, 1.199e-01, -3.0798e-02, 4.0405e-03, -2.0967e-04),
    13: (-13.565, 8.0352e-02, -2.8453e-01, 3.1158e-01, -2.5525e-01, 1.537e-01, -6.5995e-02, 1.7961e-02, -2.6368e-03, 1.5578e-04),
    14: (-11.541, -1.5578e-02, -6.0648e-02, 3.9206e-02, -1.1695e-02, 1.9127e-04, 8.7239e-04, -2.3116e-04, 2.4083e-05, -9.1403e-07),
    15: (-90.0, -2.9342e-01, 1.1975e-01, -1.1313e-02, -6.1699e-03, 2.7665e-03, -5.5689e-04, 6.3637e-05, -3.957e-06, 1.0311e-07),
    16: (-8.7835, -1.7616e-01, 9.3325e-02, -3.3245e-02, 8.7078e-03, -1.6517e-03, 2.1258e-04, -1.7117e-05, 7.6341e-07, -1.4211e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15}  # number: front surface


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
