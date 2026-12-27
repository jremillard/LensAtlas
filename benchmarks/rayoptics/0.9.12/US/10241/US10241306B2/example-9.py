"""US10241306B2/example-9: telephoto lens, 18 elements, 460.561 mm, f/3.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 460.561 / 3.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (207.585, 13.0, (1.48749, 70.23)),  # 1
    (1550.011, 47.0, None),
    (83.672, 19.7, (1.43875, 94.66)),
    (561.585, 24.34, None),
    (215.802, 3.588, (1.6968, 55.53)),  # 5
    (52.249, 17.0, (1.43875, 94.66)),
    (1149.881, 1.116, None),
    (83.478, 14.5, (1.43875, 94.66)),
    (-135.67, 2.8, (1.7725, 49.6)),
    (108.163, 45.091, None),  # 10
    (201.384, 7.0, (1.71736, 29.52)),
    (-874.411, 9.753, None),
    (0.0, 19.0, None),  # 13: stop
    (-230.408, 1.0, (1.634, 23.1)),
    (-68.28, 0.6, (1.51742, 52.43)),  # 15
    (30.624, 28.21, None),
    (31.232, 1.0, (1.92286, 20.88)),
    (25.271, 5.0, (1.497, 81.54)),
    (-195.708, 3.6, None),
    (86.152, 3.669, (1.8081, 22.76)),  # 20
    (-43.751, 0.9, (1.741, 52.64)),
    (26.477, 3.883, None),
    (-50.133, 0.9, (1.83481, 42.73)),
    (60.796, 3.3, None),
    (53.028, 6.7, (1.68893, 31.07)),  # 25
    (-28.074, 2.5, (1.92286, 20.88)),
    (-64.741, 3.486, None),
    (59.175, 11.0, (1.61293, 37)),
    (-30.502, 2.5, (1.92286, 20.88)),
    (-64.979, 31.265422, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 7.515e-07, -5.116e-10, -1e-12),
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
