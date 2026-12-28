"""US12800878B2/embodiment-4: wide-angle lens, 7 elements, 4.38 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 4.38 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.47, 1.17, (1.703, 52.4)),  # 1
    (7.57, 1.31, None),
    (3.82, 3.25, (1.536, 56)),
    (1.99, 3.3, None),
    (-7.32, 1.81, (1.536, 56)),  # 5
    (-6.04, 0.72, None),
    (5.8, 1.75, (1.514, 69.5)),
    (-10.77, 1.33, None),
    (0.0, 1.61, None),  # 9: stop
    (13.56, 1.73, (1.589, 61.1)),  # 10
    (-3.65, 1.01, (1.878, 25.7)),
    (-20.26, 0.62, None),
    (9.91, 2.39, (1.536, 56)),
    (-10.47, 0.66, None),
    (0.0, 0.9, (1.569, 56.4)),  # 15
    (0.0, 1.43, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-0.5553, 2.035e-03, -4.672e-04, 7.196e-05, -1.144e-05, 8.964e-07, -3.696e-08, 7.803e-10, -6.415e-12, -8.093e-15),
    4: (-0.7682, 5.504e-03, -1.152e-03, -1.293e-03, 5.35e-04, -1.181e-04, 1.707e-05, -1.562e-06, 8.018e-08, -1.731e-09),
    5: (0.0, -3.664e-03, -4.244e-04, 4.473e-04, -8.862e-05, 5.675e-06, 5.5065e-07, -1.298e-07, 9.501e-09, -2.564e-10),
    6: (0.0, -1.413e-03, -4.265e-04, 6.189e-04, -2.342e-04, 4.96e-05, -6.471e-06, 5.148e-07, -2.282e-08, 4.308e-10),
    13: (0.0, 1.133e-02, -5.796e-03, 1.694e-03, -3.406e-04, 4.642e-05, -4.141e-06, 2.245e-07, -6.385e-09, 6.59e-11),
    14: (0.0, 2.836e-02, -7.958e-03, 1.011e-03, 1.905e-05, -1.504e-05, 2.5115e-06, -1.928e-07, 7.525e-09, -1.203e-10),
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
