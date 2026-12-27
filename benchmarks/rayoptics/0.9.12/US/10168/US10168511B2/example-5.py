"""US10168511B2/example-5: wide-angle lens, 10 elements, 2.428 mm, f/2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.428 / 2.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.15323, 1.014, (1.80001, 28.31)),  # 1
    (3.43523, 0.984, None),
    (33.33758, 0.563, (1.53112, 55.3)),
    (4.03075, 2.704, None),
    (-10.08079, 1.012, (1.59282, 68.62)),  # 5
    (4.77602, 0.257, None),
    (5.69967, 2.254, (1.883, 40.76)),
    (-8.49353, 2.216, None),
    (0.0, 0.225, None),  # 9: stop
    (9.32705, 0.941, (1.53112, 55.3)),  # 10
    (-5.96577, 0.225, None),
    (-7.93135, 0.563, (1.804, 47.6)),
    (3.81248, 2.115, (1.497, 81.54)),
    (-4.85895, 0.225, None),
    (5.95836, 2.13, (1.53112, 55.3)),  # 15
    (-3.89435, 0.225, None),
    (-5.09007, 0.563, (1.78882, 27.9)),
    (5.29265, 2.482, (1.497, 81.54)),
    (-5.55627, 3.038, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 7.8080107e-18, 6.1940636e-02, -2.0070214e-02, -3.8324614e-03, 3.150907e-03, 6.4109407e-05, -2.8938967e-04, 1.5148628e-05, 1.4823242e-05, -2.123641e-06),
    4: (-5.4606953, 9.7622143e-04, 6.9619613e-02, -3.7673098e-03, -1.6182447e-02, 4.234896e-03, 2.8276992e-03, -1.3731741e-03, -7.8617965e-05, 1.1068612e-04, -1.3417545e-05),
    10: (0.0, 7.0954074e-18, -7.4144042e-03, -5.6122497e-03, 4.5716195e-03, -4.4164717e-03, 9.7965674e-04, 1.6154119e-03, -2.4301129e-03, 1.32316e-03, -3.1025665e-04),
    11: (0.0, -1.9203134e-17, -1.0606182e-02, 8.3378697e-04, -5.3805992e-03, 2.344076e-03, 4.1010516e-03, -5.8910383e-03, 2.2921142e-03, -2.013228e-05, -1.3323307e-04),
    15: (0.0, -9.4642841e-18, -4.0630049e-03, 1.7320433e-03, 1.4498691e-04, -2.0084169e-03, 1.4558597e-03, -2.2356807e-04, -1.6502406e-04, 7.6237195e-05, -9.4441661e-06),
    16: (0.0, -9.4642841e-18, 2.6319975e-03, -1.7413853e-03, 5.2151849e-03, -5.4019545e-03, 1.8896071e-03, 4.2665498e-04, -5.4356291e-04, 1.592947e-04, -1.6129617e-05),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
