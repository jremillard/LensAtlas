"""US10095009B2/example-2: camera lens, 14 elements, 56.68 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 56.68 / 3.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (91.9997, 4.3, (1.58913, 61.14)),  # 1
    (32728.3506, 0.1, None),
    (103.5029, 1.71, (1.57501, 41.5)),
    (37.1562, 7.1, (1.497, 81.54)),
    (800.698, 13.943, None),  # 5
    (-138.7104, 0.84, (1.883, 40.76)),
    (50.2907, 2.082, None),
    (-39.0158, 0.85, (1.72916, 54.68)),
    (41.0606, 2.3, (1.92286, 20.88)),
    (699.9873, 16.147, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (31.9576, 3.2, (1.72777, 40.33)),
    (165.8017, 6.466, None),
    (46.3121, 5.75, (1.43387, 95.2)),
    (-25.9999, 0.3, None),  # 15
    (36.9852, 1.0, (1.84666, 23.78)),
    (18.6214, 6.416, None),
    (27.9645, 3.91, (1.757, 47.82)),
    (-39.7835, 0.85, (1.801, 34.97)),
    (98.376, 14.41, None),  # 20
    (2313.4207, 2.473, (1.92286, 18.9)),
    (-69.8033, 1.0, (1.72916, 54.68)),
    (27.5001, 7.289, None),
    (0.0, 4.0, (1.48749, 70.23)),
    (-56.2921, 18.919, None),  # 25
    (0.0, 0.59, (1.54763, 54.98)),
    (0.0, 0.81, None),
    (0.0, 1.45, (1.54763, 54.98)),
    (0.0, 0.5, None),
    (0.0, 0.7, (1.49784, 54.98)),  # 30
    (0.0, 1.119, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    12: (0.0, -1.3337754e-05, 4.4407315e-06, -3.8106054e-06, 4.3233926e-07, -1.7323699e-08, -1.1735316e-09, 9.8451835e-11, -5.5841669e-12),
    13: (0.0, -3.3469314e-06, 1.4768925e-05, -3.0380374e-07, -2.703758e-07, 4.4505911e-08, -3.7651521e-10, -3.4772994e-10, 1.4037679e-11),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
