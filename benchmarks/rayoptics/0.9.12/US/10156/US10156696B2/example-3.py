"""US10156696B2/example-3: wide-angle lens, 10 elements, 5.167 mm, f/2.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.167 / 2.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.41735, 2.0, (1.85001, 43)),  # 1
    (10.39543, 3.98, None),
    (-439.58513, 2.0, (1.58313, 59.42)),
    (10.30347, 4.009, None),
    (38.18045, 4.561, (1.60372, 37.63)),  # 5
    (-23.30187, 0.2, None),
    (205.51634, 1.0, (1.85001, 43)),
    (9.47986, 1.76, None),
    (15.95767, 9.852, (1.63098, 34.93)),
    (-19.73383, 5.121, None),  # 10
    (0.0, 2.868, None),  # 11: stop
    (24.99431, 4.849, (1.52659, 63.98)),
    (-18.0336, 0.2, None),
    (72.87679, 1.067, (1.76354, 26.82)),
    (21.37518, 0.72, None),  # 15
    (0.0, 6.924, (1.618, 63.33)),
    (-8.48373, 1.0, (1.83382, 24.78)),
    (-26.31185, 0.2, None),
    (19.63797, 3.673, (1.58313, 59.42)),
    (-30.3832, 5.0, None),  # 20
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 5.345, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 1.3877788e-18, 1.1882872e-03, -8.3667228e-06, -7.5629536e-05, 2.4416316e-05, -3.7160452e-06, -3.3766401e-07, 2.2096642e-07, -1.813387e-08, -3.9433224e-09, 6.838568e-10, 1.9989983e-11, -9.6486517e-12, 2.1828433e-13, 6.3559051e-14, -3.0616853e-15, -1.628724e-16, 1.0411747e-17),
    4: (0.0, 2.0328791e-18, 1.6475665e-03, -6.7643221e-04, 2.9757977e-04, -5.9808478e-05, -8.6090391e-06, 5.2460884e-06, -3.5856636e-07, -1.528661e-07, 2.495516e-08, 1.6284966e-09, -5.6816616e-10, 8.2705161e-12, 5.8585388e-12, -3.099547e-13, -2.1989919e-14, 1.8009466e-15, -1.3770112e-17),
    19: (0.0, -8.6736174e-20, -4.844635e-05, 1.0364631e-06, -3.5156029e-06, 2.1969487e-06, -3.1438406e-07, -8.4119832e-08, 2.681274e-08, 8.9627549e-10, -8.5506592e-10, 9.0383055e-12, 1.530737e-11, -3.0839098e-13, -1.6065077e-13, 2.7239732e-15, 9.1211405e-16, -8.2875334e-18, -2.1467334e-18),
    20: (0.0, 8.6736174e-20, 1.184894e-04, -3.7148447e-05, 8.5199118e-06, 1.4524847e-06, -9.0099059e-07, 5.061453e-08, 3.1895025e-08, -3.7016922e-09, -6.1325499e-10, 8.7768311e-11, 7.0264252e-12, -1.0405205e-12, -4.83204e-14, 6.2283199e-15, 1.8291453e-16, -1.5010825e-17, -2.8291027e-19),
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
