"""US10416410B2/example-2: camera lens, 10 elements, 23.69 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 23.69 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.28774, 1.2, (1.58913, 61.13)),  # 1
    (12.94817, 7.405, None),
    (19.4671, 5.594, (1.66672, 48.32)),
    (-18.92916, 0.9, (1.48749, 70.24)),
    (85.93793, 3.917, None),  # 5
    (0.0, 3.8, None),  # 6: stop
    (-57.14426, 1.6, (1.68893, 31.08)),
    (121.1352, 0.7, None),
    (328.3835, 3.01, (1.7725, 49.6)),
    (-12.49994, 1.21, (1.74, 28.3)),  # 10
    (23.30714, 5.0, (1.883, 40.76)),
    (-16.9808, 2.664, None),
    (-21.35737, 1.9, (1.6935, 53.2)),
    (-173.17679, 5.359, None),
    (0.0, 1.26, (1.51823, 58.9)),  # 15
    (54.97426, 3.421, (1.8515, 40.78)),
    (-283.37615, 13.204, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    7: (0.0, -8.1586517e-05, -1.7029256e-05, 1.3073737e-06, -3.7666313e-07, -2.6576593e-08, 1.42807e-09, 2.682043e-10, 8.9832531e-13, -5.9473705e-12, -1.1251456e-12, -1.3657073e-13, -1.0992969e-14, 5.1737552e-17, 2.4114718e-16, 4.0537675e-17, 4.8177968e-18, 3.4156492e-20, -1.0516332e-19),
    8: (0.0, -9.6902953e-05, 1.1616329e-04, -8.8161201e-06, 1.0049367e-06, 1.2229448e-07, -2.0060995e-09, -1.5149993e-09, -2.1366303e-10, -9.8720849e-12, 1.2284589e-12, 3.2103385e-13, 4.3875888e-14, 3.388696e-15, -1.5310723e-16, -9.2782594e-17, -1.5673953e-17, -1.5374965e-18, 3.9119462e-19),
    13: (0.0, 2.5198686e-04, -5.5304541e-05, 1.427582e-04, -6.5769951e-05, 2.3543672e-05, -4.2840366e-06, -5.4270367e-07, 3.7919154e-07, -3.7105397e-08, -8.3836956e-09, 1.7699125e-09, 3.695669e-11, -2.9861375e-11, 9.9679665e-13, 2.2798919e-13, -1.3533079e-14, -6.7579132e-16, 5.0852217e-17),
    14: (0.0, 4.5273507e-04, -3.4426008e-04, 2.4060323e-04, -2.1041552e-05, -1.8282856e-05, 5.3107898e-06, 3.7522709e-08, -2.0232097e-07, 2.0090619e-08, 2.7056878e-09, -5.2930612e-10, -4.3270673e-12, 5.4637676e-12, -1.896844e-13, -2.3303956e-14, 1.3738644e-15, 2.71375e-17, -2.3406678e-18),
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
