"""US7911708B2/example-5: telephoto lens, 10 elements, 5.2 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 5.2 / 3.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.9332, 0.8, (1.90366, 31.31)),  # 1
    (15.6096, 3.4, (1.603, 65.47)),
    (132.9284, 0.7281, None),
    (21.5411, 0.7, (1.85135, 40.1)),
    (4.8, 3.0, None),  # 5
    (-6.6897, 0.6, (1.755, 52.29)),
    (17.5831, 0.3, None),
    (7.1922, 1.4, (1.82114, 24.06)),
    (148.9436, 8.17997, None),
    (0.0, 0.3, None),  # 10: stop
    (5.2502, 1.5, (1.76802, 49.23)),
    (12.4615, 0.1, None),
    (6.7844, 0.8, (2.00069, 25.46)),
    (3.2207, 2.9, (1.6172, 54)),
    (-20.3248, 0.3, None),  # 15
    (0.0, 0.7, None),
    (13.8399, 0.6, (1.883, 40.77)),
    (6.8992, 2.87007, None),
    (11.2782, 1.1, (1.5168, 64.12)),
    (35.2359, 3.1377, None),  # 20
    (0.0, 0.8, (1.5168, 64.12)),
    (0.0, 0.5, None),
    (0.0, 0.5, (1.5168, 64.12)),
    (0.0, 0.702422, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (13.5658, 2.5283e-04, -2.7878e-06, 0.0, 0.0),
    9: (-100.0, 9.908e-04, 5.5015e-05, -5.4492e-06, 2.5552e-07),
    11: (-0.4153, 6.8233e-05, 1.6396e-05, 0.0, 0.0),
    15: (-100.0, 2.6235e-04, 1.6656e-04, 0.0, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
