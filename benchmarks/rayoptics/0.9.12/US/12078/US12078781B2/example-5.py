"""US12078781B2/example-5: camera lens, 10 elements, 30.24 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 30.24 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-76.1348, 1.73, (1.9515, 29.83)),  # 1
    (15.0001, 3.19, None),
    (18.0725, 2.84, (1.92286, 20.88)),
    (-66.041, 3.0, None),
    (0.0, 4.2, None),  # 5: stop
    (-13.0001, 1.44, (1.9515, 29.83)),
    (-16.5923, 1.06, None),
    (-38.7778, 1.0, (1.92286, 18.9)),
    (24.2741, 5.39, (1.497, 81.54)),
    (-12.3773, 0.1, None),  # 10
    (321.0749, 4.67, (1.804, 46.53)),
    (-15.0, 1.5, None),
    (105.7274, 2.87, (2.1042, 17.02)),
    (-48.1042, 0.71, (1.91082, 35.25)),
    (15.5506, 11.99, None),  # 15
    (72.8761, 1.1, (1.804, 46.53)),
    (25.7022, 4.05, (1.48749, 70.24)),
    (-183.2984, 21.3, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 0.018224, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.795008e-04, -1.2768788e-05, 2.2581673e-07, -1.4474178e-09, -3.4512091e-11, 7.5137553e-13, -4.0449003e-15),
    2: (0.0, 4.9649727e-04, -1.2408547e-05, 1.4782551e-07, 1.1413604e-09, -4.7074741e-11, -6.2725959e-13, 1.9481145e-14),
    6: (0.0, 2.97010703e-04, -7.3623094e-07, -3.6350826e-08, -1.3747205e-09, 1.7369773e-11, 2.0405753e-13, -3.7613652e-15),
    7: (0.0, 4.5267274e-04, 8.733422e-07, -2.5119411e-08, -1.0133429e-09, 1.0990016e-11, 8.4017708e-14, -1.782763e-16),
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
