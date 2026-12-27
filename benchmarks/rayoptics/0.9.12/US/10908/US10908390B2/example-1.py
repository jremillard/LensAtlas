"""US10908390B2/example-1: miniature camera lens, 6 elements, 3.24 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.24 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (2.0256, 0.503, (1.544, 55.57)),
    (16.6496, 0.02, None),
    (2.0445, 0.22, (1.661, 20.37)),
    (1.5074, 0.412, None),  # 5
    (8.1757, 0.811, (1.535, 55.66)),
    (-5.1446, 0.205, None),
    (-1.7899, 0.321, (1.661, 20.37)),
    (-3.1664, 0.03, None),
    (1.9115, 0.582, (1.535, 55.66)),  # 10
    (7.9843, 0.382, None),
    (1.3351, 0.376, (1.535, 55.66)),
    (0.8311, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2273, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.5233217, 8.158016e-03, -2.680143e-02, 5.137872e-02, -4.552239e-02, 1.736895e-02, 0.0, 0.0),
    3: (0.0, -1.186416e-01, 3.764648e-01, -5.503932e-01, 4.653073e-01, -2.08568e-01, 3.84652e-02, 0.0),
    4: (-9.411926, -1.450062e-01, 3.344519e-01, -4.295233e-01, 3.207126e-01, -1.25063e-01, 1.386252e-02, 0.0),
    5: (-9.811593, 1.394336e-01, -3.395908e-01, 5.684687e-01, -5.310654e-01, 2.485474e-01, -4.444037e-02, 0.0),
    6: (-41.00811, -4.358539e-02, -4.043112e-02, 4.50164e-02, -6.41014e-02, 2.96733e-02, 0.0, 0.0),
    7: (13.42633, -1.250347e-01, 8.279887e-02, -8.327833e-02, -1.00823e-01, 2.374766e-01, -1.46713e-01, 2.998e-02),
    8: (0.0, 4.363393e-03, 2.802829e-01, -6.230058e-01, 6.042873e-01, -2.629289e-01, 4.18462e-02, -2.929831e-04),
    9: (-9.736357, -1.111305e-01, 2.236093e-01, -2.998281e-01, 2.238453e-01, -8.199681e-02, 1.14899e-02, 4.832112e-05),
    10: (-2.568235, -6.345976e-02, 7.572655e-02, -9.471745e-02, 5.074949e-02, -1.527542e-02, 2.053298e-03, -2.607511e-05),
    11: (15.8769, 2.918876e-02, -6.743946e-03, -2.43496e-02, 9.529753e-03, -1.417569e-03, 6.65518e-05, 1.434388e-07),
    12: (-4.473342, -3.986822e-01, 2.119517e-01, -8.228684e-02, 2.663079e-02, -6.373961e-03, 9.217919e-04, -5.83551e-05),
    13: (-3.159869, -2.328529e-01, 1.607361e-01, -7.667786e-02, 2.299421e-02, -4.000615e-03, 3.645826e-04, -1.341432e-05),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
