"""US9618728B2/example-1: camera lens, 13 elements, 49.81 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 49.81 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (182.1189, 1.25, (1.80809, 22.76)),  # 1
    (23.5133, 5.91, (1.497, 81.54)),
    (-58.0868, 0.1, None),
    (25.493, 4.0, (1.80139, 45.45)),
    (-145.8843, 1.6, None),  # 5
    (-77.6983, 1.1, (1.83441, 37.28)),
    (20.0, 2.44, None),
    (-65.9381, 0.94, (1.5168, 64.2)),
    (23.2572, 2.3, (2.00272, 19.32)),
    (47.9624, 9.0, None),  # 10
    (57.117, 3.15, (2.00069, 25.46)),
    (-96.5771, 2.87, None),
    (0.0, 15.88, None),  # 13: stop
    (-146.7867, 2.1, (2.001, 29.13)),
    (-50.5656, 0.1, None),  # 15
    (56.0377, 3.83, (1.72916, 54.68)),
    (-20.0128, 0.95, (1.84666, 23.78)),
    (33.3059, 1.5, None),
    (46.0122, 3.07, (2.001, 29.13)),
    (-76.7327, 1.7, None),  # 20
    (-58.4742, 1.0, (1.90366, 31.32)),
    (26.8039, 1.67, None),
    (29.1424, 3.3, (1.7725, 49.6)),
    (227.3277, 1.0, None),
    (0.0, 1.22, (1.5168, 64.2)),  # 25
    (0.0, 23.39, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    4: (0.222343, -3.6035405e-05, 8.7742647e-06, -3.1504332e-06, 3.0714624e-07, -1.6353093e-09, -1.7391527e-09, -3.2922576e-11, 1.9638437e-12, 3.0961977e-12, -4.6419074e-14, -3.1708403e-14, -1.8644455e-15, 5.6612429e-16, -2.3833709e-17),
    7: (-0.42305046, -7.2961393e-05, 3.1230355e-05, -6.5467676e-06, 4.0588512e-07, 4.1153931e-08, -5.5366383e-09, 1.49429e-10, -8.4960165e-11, 1.5208835e-11, -7.0633849e-13, 0.0, 0.0, 0.0, 0.0),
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
