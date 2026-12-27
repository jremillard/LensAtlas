"""US9063320B2/embodiment-7: miniature camera lens, 6 elements, 7.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 7.55 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (3.39, 1.332, (1.627, 63.3)),
    (21.252, 0.11, None),
    (0.0, 0.17, None),  # 4: stop
    (6.805, 0.58, (1.651, 21.54)),  # 5
    (3.5, 0.428, None),
    (-94.674, 0.55, (1.544, 56.11)),
    (27.562, 0.084, None),
    (8.344, 0.99, (1.544, 56.11)),
    (48.879, 0.619, None),  # 10
    (-14.741, 1.469, (1.544, 56.11)),
    (-2.079, 0.164, None),
    (-11.766, 0.9, (1.544, 56.11)),
    (2.346, 0.431, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.518, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 1.5892e-04, -2.3734e-05, 4.0818e-05, -1.5847e-06, 0.0, 0.0),
    3: (0.0, -7.8092e-03, 3.3398e-03, -5.4882e-04, 3.1744e-05, 0.0, 0.0),
    5: (0.0, -2.6316e-02, 9.4402e-03, -1.8123e-03, 1.3035e-04, 0.0, 0.0),
    6: (0.0, -2.2933e-02, 8.4821e-03, -1.7452e-03, 1.618e-04, 0.0, 0.0),
    8: (0.0, -1.5802e-03, 5.3818e-04, 1.0904e-04, 7.8264e-06, 0.0, 0.0),
    9: (0.0, -1.2824e-02, 2.6316e-04, 1.9175e-04, -3.2604e-05, 0.0, 0.0),
    10: (0.0, -6.8583e-03, -1.6274e-03, 1.2149e-04, -2.5329e-05, 0.0, 0.0),
    11: (0.0, 1.228e-04, -9.7444e-04, -4.0222e-04, 7.8132e-05, -1.075e-05, 0.0),
    12: (-5.7072, -6.7691e-03, 1.6068e-03, -3.2419e-04, 3.4106e-05, -1.2459e-06, 0.0),
    13: (-81.535, -1.6052e-02, 1.0126e-03, 3.5748e-05, -3.6216e-06, 5.6915e-08, 0.0),
    14: (-9.6281, -1.1253e-02, 1.1546e-03, -1.1143e-04, 6.1676e-06, -2.1334e-07, 4.037e-09),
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
