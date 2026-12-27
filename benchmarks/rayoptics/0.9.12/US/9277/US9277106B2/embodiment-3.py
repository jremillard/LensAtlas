"""US9277106B2/embodiment-3: camera lens, 6 elements, 28.13 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 28.13 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.79, 0.75, (1.617, 31)),  # 1
    (12.24, 1.73, (1.773, 49.62)),
    (35.7, 1.82, None),
    (0.0, 6.2, None),  # 4: stop
    (-7.33, 0.75, (1.689, 31.16)),  # 5
    (-28.75, 0.3, None),
    (-32.58, 2.34, (1.773, 49.62)),
    (-12.69, 0.2, None),
    (14.79, 4.05, (1.773, 49.46)),
    (-23.15, 1.2, None),  # 10
    (-36.07, 0.85, (1.821, 42.7)),
    (23.88, 18.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0879, -2.3698e-04, 1.609e-05, -5.8006e-07, 8.7765e-09),
    6: (0.0, -4.8513e-04, 1.8175e-05, -3.9395e-07, 4.133e-09),
    9: (0.2115, -1.6322e-04, 5.7318e-07, -1.3319e-08, 4.8852e-11),
    10: (0.0, 3.8232e-04, -7.9918e-06, 7.931e-08, -3.5939e-10),
    12: (0.0, -1.6801e-04, 4.7996e-06, -6.2591e-08, 2.9945e-10),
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
