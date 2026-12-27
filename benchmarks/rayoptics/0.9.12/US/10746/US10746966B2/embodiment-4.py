"""US10746966B2/embodiment-4: miniature camera lens, 6 elements, 9.081 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.081 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.305, 1.17, (1.544, 56)),  # 1: stop
    (6.449, 0.424, None),
    (31.066, 0.611, (1.535, 57.1)),
    (-6.202, 0.122, None),
    (18.265, 0.442, (1.661, 20.4)),  # 5
    (3.203, 0.369, None),
    (4.856, 0.403, (1.661, 20.4)),
    (3.464, 0.734, None),
    (-6.689, 0.399, (1.544, 56)),
    (9.5, 0.246, None),  # 10
    (11.896, 0.677, (1.661, 20.4)),
    (-10.135, 0.1, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.497, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.31117, 7.9404e-04, -2.6067e-04, -8.0806e-05, -3.0135e-05, -1.0233e-05, -3.0357e-06, -7.1499e-07),
    2: (0.0, 1.0064e-03, -6.6577e-04, -2.522e-04, -6.1403e-05, -1.3905e-05, -3.7462e-06, 1.3081e-06),
    3: (0.0, -9.9237e-06, 1.0203e-03, 2.3415e-04, -2.8387e-05, -4.7194e-05, -2.068e-05, -1.4143e-05),
    4: (0.0, -6.436e-04, -8.4471e-04, -3.012e-04, -1.9537e-04, -1.7586e-04, -9.7762e-05, 4.5446e-05),
    5: (0.0, -2.7384e-03, -9.4757e-04, -6.1019e-04, -3.5273e-04, -1.5604e-04, -8.5653e-06, 1.7329e-05),
    6: (0.0, 8.3614e-03, 5.9487e-03, 4.0053e-03, 2.0994e-03, 1.3656e-03, 1.071e-03, 7.5013e-04),
    7: (0.0, -1.0498e-02, -2.2693e-03, -1.9475e-04, 1.6491e-03, 2.32e-03, 1.3499e-03, -7.1875e-04),
    8: (0.0, 1.1806e-02, 2.4782e-03, 1.3242e-03, 6.7469e-04, 8.6565e-05, 1.7555e-04, -1.051e-04),
    9: (0.0, -2.1697e-04, 3.4717e-03, 1.3078e-04, 6.5622e-06, -9.9058e-05, -5.3022e-05, 1.3664e-05),
    10: (0.0, -7.6737e-03, -2.155e-03, -4.7328e-04, 8.7678e-05, -2.8039e-05, -5.1983e-06, 1.2342e-06),
    11: (0.0, -5.0827e-03, -1.3185e-03, -6.3954e-05, -6.6865e-06, -8.5498e-06, -1.634e-06, 1.6469e-06),
    12: (0.0, -9.4683e-03, -3.2055e-04, -4.2304e-05, -2.3659e-07, 3.8864e-06, -5.346e-06, 1.396e-06),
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
