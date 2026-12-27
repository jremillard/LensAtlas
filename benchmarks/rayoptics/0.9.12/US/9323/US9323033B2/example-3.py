"""US9323033B2/example-3: camera lens, 19 elements, 1 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.4096, 0.52, (1.80518, 25.42)),  # 1
    (13.2276, 2.27, (1.497, 81.54)),
    (-109.3394, 0.02, None),
    (24.1568, 1.05, (1.497, 81.54)),
    (-322.5301, 0.02, None),  # 5
    (9.7071, 1.22, (1.804, 46.58)),
    (25.7766, 0.21, None),
    (14.428, 0.19, (1.883, 40.76)),
    (1.853, 1.07, None),
    (-6.0249, 0.17, (1.883, 40.76)),  # 10
    (8.4718, 0.02, None),
    (4.1383, 1.03, (1.84661, 23.78)),
    (-4.4428, 0.18, (1.83481, 42.73)),
    (36.822, 9.73, None),
    (0.0, 0.52, None),  # 15: stop
    (-11560.0412, 1.06, (1.80809, 22.76)),
    (-2.9546, 0.47, (1.83481, 42.73)),
    (6.1754, 0.12, None),
    (5.4851, 1.01, (1.58313, 59.46)),
    (-30.8703, 0.35, None),  # 20
    (6.4985, 0.21, (1.85026, 32.27)),
    (3.635, 1.28, (1.51823, 58.9)),
    (-10.431, 0.35, None),
    (-11.0019, 0.47, (1.90366, 31.32)),
    (-119.6109, 2.09, None),  # 25
    (14.7558, 1.19, (1.48749, 70.23)),
    (-4.4427, 0.22, (1.92286, 20.88)),
    (-8.7698, 0.12, None),
    (7.4432, 1.45, (1.58313, 59.46)),
    (-5.4735, 0.36, None),  # 30
    (-6.3357, 0.23, (1.83481, 42.73)),
    (6.3453, 1.3, (1.61293, 37)),
    (-4.7796, 2.39, None),
    (0.0, 4.92, (1.70155, 41.1)),
    (0.0, 1.58, (1.51632, 64)),  # 35
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    19: (-10.4414576, 6.301119e-06, 7.7461405e-03, 5.6935686e-04, -2.0333023e-03, 2.0139162e-03, -2.2242185e-03, 9.7664316e-04, 7.6768163e-04, -1.2462783e-03, 6.8476656e-04, -1.5066669e-04, -1.4194123e-05, 1.3394577e-05, -1.8934929e-06),
    20: (-1.14674591, -6.0685373e-05, 6.142608e-04, -2.4989111e-03, 5.3091258e-03, -6.2156287e-03, 3.5407743e-03, -1.0919031e-04, -8.255264e-04, 1.3173181e-06, 4.5402504e-04, -2.5825752e-04, 4.7088359e-05, 2.8765524e-06, -1.3924124e-06),
    29: (-3.417927, 8.5847683e-07, -2.2680531e-04, 1.2348659e-03, -9.3205475e-04, 2.0945628e-04, 3.5398093e-05, 4.9122819e-05, -5.3513153e-05, -8.6108485e-08, 1.5944685e-05, -7.9911995e-06, 1.9136393e-06, -2.4656927e-07, 1.4111781e-08),
    30: (-2.4812376, 1.8117393e-07, 2.5707788e-04, 4.197653e-05, -1.8822174e-05, 2.8981098e-05, -2.5230538e-05, 1.3242232e-05, -2.7448912e-06, -1.085226e-06, 9.1852957e-07, -2.4549231e-07, 1.7262141e-08, 4.0849411e-09, -6.4810109e-10),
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
