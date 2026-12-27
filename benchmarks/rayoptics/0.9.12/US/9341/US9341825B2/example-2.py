"""US9341825B2/example-2: wide-angle lens, 10 elements, 12.36 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 12.36 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.412, 3.0, (1.7725, 49.6)),  # 1
    (13.802, 8.222, None),
    (836.077, 1.7, (1.7725, 49.6)),
    (14.967, 4.651, None),
    (40.557, 3.0, (1.84666, 23.8)),  # 5
    (173.187, 15.161, None),
    (35.16, 0.8, (1.84666, 23.8)),
    (26.5, 3.0, (1.54814, 45.8)),
    (-70.576, 14.298, None),
    (0.0, 1.0, None),  # 10: stop
    (14.49, 2.0, (1.497, 81.6)),
    (73.143, 5.335, None),
    (17.625, 2.4, (1.48749, 70.4)),
    (-24.134, 0.8, None),
    (-17.784, 1.2, (1.79952, 42.2)),  # 15
    (12.221, 7.945, (1.48749, 70.4)),
    (-13.858, 1.0, None),
    (-19.561, 1.5, (1.7725, 49.6)),
    (-32.46, 22.00441, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.53307e-05, -1.25166e-07, 4.72337e-10, -1.29958e-12),
    4: (0.0, -4.20204e-05, -2.02328e-07, -3.49806e-10, -2.14128e-12),
    19: (0.0, 5.39287e-05, 1.72745e-07, 1.53889e-09, -1.40743e-11),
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
