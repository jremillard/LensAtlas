"""US7649699B2/embodiment-1: camera lens, 20 elements, 293.99 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 293.99 / 4.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (160.972, 8.58, (1.4887, 70.2)),  # 1
    (-222.609, 0.6, (1.6356, 22.7)),
    (-187.606, 0.1, (1.5648, 20)),
    (-207.717, 0.6, (1.6356, 22.7)),
    (-178.648, 0.1, (1.5648, 20)),  # 5
    (-189.59, 0.15, None),
    (112.991, 6.4, (1.487, 70.4)),
    (818.071, 0.1, (1.5425, 29)),
    (560.358, 0.4, (1.5532, 39.8)),
    (812.156, 7.61, None),  # 10
    (-220.209, 3.4, (1.7534, 27.5)),
    (422.242, 0.15, None),
    (55.406, 7.65, (1.487, 70.4)),
    (158.441, 11.28, None),
    (50.781, 3.0, (1.666, 47)),  # 15
    (36.905, 10.79, None),
    (0.0, 0.0, None),  # 17: stop
    (0.0, 4.0, None),
    (193.99, 3.72, (1.7473, 26.3)),
    (-119.286, 2.0, (1.885, 41)),  # 20
    (81.708, 30.56, None),
    (82.18, 1.6, (1.85, 23)),
    (32.099, 6.12, (1.7304, 52.4)),
    (-108.969, 0.15, None),
    (0.0, 0.0, None),  # 25
    (69.749, 3.65, (1.872, 33.5)),
    (-114.699, 1.5, (1.7735, 50.3)),
    (28.66, 9.92, None),
    (-39.991, 1.5, (1.7043, 53.8)),
    (792.944, 0.82, None),  # 30
    (67.681, 7.81, (1.6192, 34.7)),
    (-27.416, 1.8, (1.8207, 45.8)),
    (-61.207, 83.95, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (-0.42536, 7.8768e-09, 2.2046e-12),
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
