"""US11906715B2/example-2: camera lens, 12 elements, 30.906 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 30.906 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (104.47029, 1.291, (1.7537, 52.63)),  # 1
    (15.89522, 7.97, None),
    (-291.95379, 1.5, (1.516, 77.54)),
    (31.93399, 2.445, None),
    (42.75743, 6.506, (1.82507, 23.76)),  # 5
    (100.97491, 7.68, None),
    (38.55662, 5.135, (1.58, 63.82)),
    (-65.12036, 6.102, None),
    (24.69836, 1.41, (1.76081, 41.68)),
    (12.91696, 6.711, (1.62049, 60.37)),  # 10
    (71.38147, 6.51, None),
    (0.0, 4.056, None),  # 12: stop
    (32.08293, 1.5, (1.88927, 39.07)),
    (10.85144, 4.843, (1.58961, 66.21)),
    (107.18997, 4.9, None),  # 15
    (-89.90856, 5.0, (1.54955, 63.09)),
    (-20.85723, 1.237, None),
    (-64.08739, 5.516, (2, 19.84)),
    (-18.12725, 1.01, (1.8, 25)),
    (69.23273, 7.83, None),  # 20
    (89.85994, 3.122, (1.66118, 58.44)),
    (901.54915, 24.875, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.003, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 1.0288468e-05, -9.4999688e-07, 1.0087618e-08, 4.0896001e-11, 3.7316777e-11, 2.3147219e-13, -3.115972e-14, -4.1643952e-15, -1.6848162e-16, -2.3056204e-17, 2.4631948e-18, 7.1204198e-20, 8.7300955e-21, -5.4394755e-22, -4.8998053e-23, 1.66129e-24, 2.3913314e-26),
    2: (0.0, -2.5251951e-06, -1.7502288e-06, 3.8008839e-08, 7.6773366e-10, -3.7247454e-10, -1.3229091e-11, -4.488771e-13, -5.1085339e-14, 1.2046523e-14, -7.0899201e-16, 4.0890638e-17, 2.6780382e-18, -9.504325e-19, 7.2501252e-20, -5.5528618e-22, -1.7085435e-22, 4.4479295e-24),
    16: (0.0, -2.7724468e-05, 9.4568703e-07, -1.158685e-07, -7.8626675e-08, 6.2147787e-09, 1.9094713e-09, -7.3415852e-11, -1.6691031e-11, -1.20117e-12, 1.9822903e-13, -2.3701735e-16, 1.3981547e-16, -8.1283916e-17, 3.4758445e-17, -1.06993e-18, -4.5723232e-19, 2.8967385e-20),
    17: (0.0, 4.7085228e-08, -2.73169e-06, 4.8467173e-07, -7.6590038e-08, 3.2996243e-09, 1.4969822e-10, 1.1199435e-11, -2.5607321e-13, -8.8958188e-14, -4.2686601e-14, 9.8090849e-16, 3.0250212e-16, 1.0082628e-17, -1.7896603e-19, -9.8619023e-21, -3.2839404e-20, 2.1095476e-21),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
