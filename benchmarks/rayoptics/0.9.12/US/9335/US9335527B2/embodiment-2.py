"""US9335527B2/embodiment-2: camera lens, 9 elements, 4.87 mm, f/3.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.87 / 3.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.47, 0.5, (1.9650826, 18.75)),  # 1: stop
    (14.4, 2.45, (1.5928244, 68.62)),
    (-81.18, 0.511, None),
    (-40.59, 0.4, (1.7853308, 41.57)),
    (5.471, 1.8236, None),  # 5
    (62.84, 0.6, (1.5312001, 56.5)),
    (8.244, 0.13, None),
    (10.656, 1.2, (2.1042006, 17)),
    (25.63, 12.404, None),
    (4.88, 1.32, (1.5891301, 61.24)),  # 10
    (-13.49, 0.1, None),
    (5.315, 1.15, (1.4969971, 81.61)),
    (10.07, 0.46, (1.7847003, 26.3)),
    (3.28, 4.686, None),
    (27.25, 1.65, (1.5312001, 56.51)),  # 15
    (-14.44, 3.46, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.364, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-4.96168, 1.49e-05, 2.48e-07, -9.48e-09, 1.07e-10),
    5: (-0.34127, 6.99e-04, 6.03e-05, 4.2e-06, -1.99e-07),
    6: (10.0, -1.23e-03, 2.27e-04, -1.23e-05, 1.28e-07),
    7: (0.144578, -2.39e-03, 1.64e-04, -1.3e-05, 2.55e-07),
    10: (-0.6742, -3.85e-04, 2.65e-06, -4.76e-06, -4.32e-07),
    11: (-0.87862, 4.33e-04, 3.2e-06, -7.13e-06, -3.05e-07),
    15: (9.960815, 1.63e-03, -1.83e-04, 9.81e-06, -2.16e-07),
    16: (-2.60425, 2.46e-03, -2.66e-04, 1.31e-05, -2.64e-07),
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
