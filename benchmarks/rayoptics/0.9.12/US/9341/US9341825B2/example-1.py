"""US9341825B2/example-1: wide-angle lens, 11 elements, 12.36 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 12.36 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.48, 3.5, (1.7725, 49.6)),  # 1
    (13.585, 8.031, None),
    (363.241, 3.0, (1.7725, 49.6)),
    (14.785, 6.14, None),
    (41.413, 3.0, (1.84666, 23.8)),  # 5
    (252.681, 18.246, None),
    (32.111, 1.0, (1.84666, 23.8)),
    (21.588, 3.0, (1.54814, 45.8)),
    (-69.778, 8.857, None),
    (0.0, 1.0, None),  # 10: stop
    (12.571, 2.0, (1.48749, 70.4)),
    (-20.081, 1.0, (1.7725, 49.6)),
    (-40.683, 4.652, None),
    (-21.445, 2.4, (1.48749, 70.2)),
    (-10.823, 0.8, None),  # 15
    (-18.759, 1.697, (1.79952, 42.2)),
    (10.613, 6.5, (1.48749, 70.4)),
    (-11.579, 1.0, None),
    (-10.012, 1.5, (1.7725, 49.6)),
    (-13.233, 20.512266, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.57723e-05, -1.16818e-07, -2.55655e-10, -2.78214e-12),
    14: (0.0, -2.11457e-04, -3.16202e-07, -7.37882e-08, 2.63416e-09),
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
