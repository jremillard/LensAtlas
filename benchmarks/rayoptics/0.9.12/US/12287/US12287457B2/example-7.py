"""US12287457B2/example-7: camera lens, 17 elements, 32.015 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 32.015 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (125.7062, 2.0, (1.481, 58.56)),  # 1
    (31.10811, 16.659, None),
    (-41.62266, 1.85, (1.48381, 58.04)),
    (-180.22621, 0.433, None),
    (577.01458, 4.667, (1.99827, 17.5)),  # 5
    (-128.95645, 2.98, None),
    (-60.32679, 1.6, (1.59799, 38.2)),
    (120.77856, 0.293, None),
    (96.79214, 16.506, (1.59282, 68.62)),
    (-34.5176, 2.0, (1.96322, 27.49)),  # 10
    (-55.32247, 0.1, None),
    (548.34765, 4.0, (2.00069, 25.46)),
    (-260.44696, 0.1, None),
    (114.07574, 8.107, (1.5931, 61.42)),
    (-125.02189, 0.1, None),  # 15
    (45.39753, 5.907, (1.61698, 60.5)),
    (97.76183, 0.36, None),
    (35.30164, 8.671, (1.86596, 41.4)),
    (451.4364, 1.01, (1.75562, 27.22)),
    (36.94392, 1.85, None),  # 20
    (61.14358, 1.3, (1.77421, 26.29)),
    (21.24536, 9.368, None),
    (0.0, 10.658, None),  # 23: stop
    (-22.22605, 1.21, (1.87078, 21.46)),
    (-110.31722, 3.5, (1.9439, 26.98)),  # 25
    (-31.87002, 0.1, None),
    (35.62614, 7.192, (1.91949, 36.05)),
    (-42.5613, 1.21, (1.69463, 30.38)),
    (31.56263, 2.0, None),
    (60.21733, 4.592, (1.8061, 40.73)),  # 30
    (-69.19818, 11.01, None),
    (0.0, 2.15, (1.54763, 54.98)),
    (0.0, 1.31, None),
    (0.0, 0.7, (1.49784, 54.98)),
    (0.0, 1.114, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    30: (0.0, -3.8832363e-06, -1.3837629e-07, 4.5016314e-09, -8.2103198e-11, 8.5623613e-13, -5.2452031e-15, 1.8371138e-17, -3.2833677e-20, 2.1581715e-23),
    31: (0.0, 5.1039857e-06, -1.2077911e-07, 3.7710259e-09, -6.7507922e-11, 6.8923185e-13, -4.021523e-15, 1.2813265e-17, -1.8796185e-20, 6.7070565e-24),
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
