"""US9341825B2/example-3: wide-angle lens, 10 elements, 12.36 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 12.36 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.46, 3.352, (1.7725, 49.6)),  # 1
    (13.816, 8.191, None),
    (881.987, 2.964, (1.8045, 39.6)),
    (14.678, 4.677, None),
    (37.699, 3.0, (1.84666, 23.8)),  # 5
    (654.674, 15.689, None),
    (39.542, 0.8, (1.84666, 23.8)),
    (29.233, 3.0, (1.54814, 45.8)),
    (-64.786, 12.741, None),
    (0.0, 1.0, None),  # 10: stop
    (13.938, 2.0, (1.497, 81.6)),
    (46.828, 5.971, None),
    (16.096, 2.4, (1.48749, 70.4)),
    (-21.177, 0.8, None),
    (-15.876, 1.2, (1.79952, 42.2)),  # 15
    (12.219, 6.671, (1.48749, 70.4)),
    (-12.135, 1.0, None),
    (-16.671, 1.5, (1.7725, 49.6)),
    (-29.185, 22.062875, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.4781e-05, -2.6604e-07, 1.43137e-09, -3.59785e-12),
    4: (0.0, -3.27993e-05, -4.89322e-07, 1.98776e-09, -9.74853e-12),
    19: (0.0, 5.92566e-05, 2.67946e-07, 2.10245e-10, -9.49002e-13),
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
