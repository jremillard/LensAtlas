"""US9477081B2/example-1: wide-angle lens, 13 elements, 2.41 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 2.41 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1000.0, 1.241, (1.58313, 59.46)),  # 1
    (13.3282, 2.631, None),
    (12.85096, 0.802, (1.618, 63.33)),
    (6.08438, 3.45, None),
    (-22.45186, 0.802, (1.43875, 94.93)),  # 5
    (6.08302, 1.194, None),
    (55.36161, 1.137, (1.90366, 31.32)),
    (5.437, 4.102, (1.738, 32.26)),
    (-10.33862, 0.288, None),
    (-6.36068, 1.269, (1.43875, 94.93)),  # 10
    (-660.73765, 1.487, None),
    (24.8441, 3.162, (1.90366, 31.32)),
    (5.151, 3.581, (1.64769, 33.79)),
    (-14.96221, 0.0, None),
    (0.0, 0.181, None),  # 15: stop
    (9.40417, 4.941, (1.43875, 94.93)),
    (-9.40417, 0.171, None),
    (28.87657, 0.811, (1.883, 40.76)),
    (5.675, 4.017, (1.497, 81.54)),
    (-16.3035, 0.18, None),  # 20
    (8.75786, 3.699, (1.497, 81.54)),
    (-10.062, 0.801, (1.90366, 31.32)),
    (-20.67784, 0.58, None),
    (0.0, 0.09, (1.51633, 64.14)),
    (0.0, 0.55, None),  # 25
    (0.0, 0.25, (1.51633, 64.14)),
    (0.0, 1.0, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 2.756, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (-45.196974, 4.7400288e-03, -1.4081537e-03, 1.7195504e-04, -8.576199e-06, -4.4695152e-08, 1.3075246e-08, 3.3224865e-10, 5.2827768e-11, -1.1292686e-11, 3.3804326e-13, 6.0928103e-15, 3.046274e-18, 8.2222957e-19, 1.2548862e-19, 1.152257e-20, -1.4907651e-22, -3.7432254e-22),
    2: (-0.38061934, 5.7738024e-03, -1.6826135e-03, 1.7438106e-04, -6.6888333e-06, 3.6873974e-08, -1.0298212e-09, 5.1736837e-10, 2.0977521e-11, -1.3452757e-11, 4.7614258e-13, 2.4109259e-14, -9.0689692e-19, -3.3286134e-19, -7.0378569e-20, -1.4790654e-20, -2.7969952e-21, -4.7731322e-22),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
