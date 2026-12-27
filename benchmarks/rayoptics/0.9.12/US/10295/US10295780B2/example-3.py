"""US10295780B2/example-3: telephoto lens, 15 elements, 77.81 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 77.81 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (120.7575, 4.5, (1.6968, 55.53)),  # 1
    (-120.7575, 0.1, None),
    (58.3491, 5.5, (1.53775, 74.7)),
    (-174.9576, 1.26, None),
    (-81.9914, 1.1, (1.6727, 32.1)),  # 5
    (32.3155, 2.66, None),
    (28.4881, 5.65, (1.61881, 63.85)),
    (-82.19, 1.97, None),
    (-110.6367, 1.35, (1.58313, 59.46)),
    (23.5492, 2.5, None),  # 10
    (170.7533, 0.89, (1.883, 40.76)),
    (19.3272, 5.0, (2.00069, 25.46)),
    (74.5524, 17.52, None),
    (0.0, 24.36, None),  # 14: stop
    (94.91, 4.2, (1.43875, 94.94)),  # 15
    (-41.8106, 0.1, None),
    (41.8701, 6.0, (1.497, 81.54)),
    (-28.8418, 0.95, (1.74077, 27.79)),
    (-60.5507, 6.56, None),
    (-54.6766, 3.65, (1.92119, 23.96)),  # 20
    (-22.3693, 0.96, (1.697, 48.52)),
    (26.2331, 3.84, None),
    (38.4822, 4.2, (1.91082, 35.25)),
    (-194.4411, 1.01, None),
    (-76.3139, 4.43, (1.883, 40.76)),  # 25
    (-32.0676, 1.01, (1.80809, 22.76)),
    (190.9022, 26.56, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    7: (0.0, -3.400629e-06, -1.8603345e-08, 3.6505007e-10, -4.9201953e-12, 4.0232261e-14, -1.9651082e-16, 5.2512795e-19, -5.9180911e-22),
    9: (0.0, -1.4025164e-05, -2.5559372e-08, 3.9882976e-09, -7.2989117e-11, 7.0785694e-13, -4.0330754e-15, 1.2804472e-17, -1.7268578e-20),
    10: (0.0, -1.7083985e-05, -2.0556256e-07, 9.5584679e-09, -1.7322201e-10, 1.7739436e-12, -1.0806291e-14, 3.6950285e-17, -5.3825936e-20),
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
