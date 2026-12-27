"""US10107993B2/example-10: miniature camera lens, 5 elements, 0.7 mm, f/2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.7 / 2.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.0, 0.9, (1.883, 40.76)),  # 1
    (5.663, 4.31, None),
    (28.394, 1.53, (1.5255, 55.2)),
    (1.309, 1.97, None),
    (6.083, 2.16, (1.61441, 25.11)),  # 5
    (-4.289, 1.69, None),
    (0.0, 0.11, None),  # 7: stop
    (3.488, 1.62, (1.5255, 55.2)),
    (-0.813, 0.1, None),
    (-1.119, 0.5, (1.61441, 25.11)),  # 10
    (-2.77, 0.4, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.54429, 69.85)),
    (0.0, 0.11, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.19909e-02, -1.83652e-03, 9.20249e-05, -1.6163e-06),
    4: (-0.854, 1.75517e-02, -1.03019e-02, 9.26201e-04, -3.90454e-05),
    5: (0.0, -4.63397e-04, 2.90018e-03, -2.92313e-04, -3.23995e-07),
    6: (0.0, 1.31252e-02, 4.55045e-04, -1.11808e-04, 1.63501e-06),
    8: (0.0, -3.87854e-02, -2.21237e-02, -1.12268e-04, -1.62412e-01),
    9: (-0.719, 1.42583e-01, -1.15221e-01, 4.87687e-02, -3.81795e-02),
    10: (0.0, 2.21906e-02, -1.06222e-01, 7.86827e-03, 4.72639e-02),
    11: (2.57, -1.6193e-02, -2.8323e-02, 2.19284e-02, 8.254e-04),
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
