"""US10416410B2/example-4: camera lens, 10 elements, 24.527 mm, f/2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 24.527 / 2.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.97844, 1.5, (1.755, 52.32)),  # 1
    (13.25118, 8.093, None),
    (26.09458, 5.01, (1.6968, 55.53)),
    (-20.08539, 1.5, (1.51633, 64.14)),
    (-102.16112, 4.077, None),  # 5
    (0.0, 5.614, None),  # 6: stop
    (-480.18473, 1.3, (1.85135, 40.1)),
    (41.79826, 0.492, None),
    (285.69331, 4.707, (1.83481, 42.72)),
    (-10.25301, 0.91, (1.69895, 30.13)),  # 10
    (61.82409, 3.183, (1.883, 40.76)),
    (-24.9053, 2.664, None),
    (-66.54907, 1.75, (1.713, 53.87)),
    (142.08786, 5.359, None),
    (0.0, 1.01, (1.5927, 35.31)),  # 15
    (19.5285, 4.5, (1.755, 52.32)),
    (242.35915, 13.149, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    7: (0.0, 4.6905019e-04, -9.1730786e-05, 3.9819032e-06, -1.5212145e-06, 5.6798443e-09, 3.4981423e-08, -1.7880681e-08, 1.4385555e-09, 1.0850454e-10, 1.4003008e-11, -4.4461725e-13, -1.2997858e-13, -4.9436678e-14, -4.0134166e-15, -4.6353567e-16, 9.4133237e-17, 4.9314373e-17, -4.9350539e-18),
    8: (0.0, 4.3531826e-04, 5.3426371e-07, -9.4447434e-06, -4.2562299e-07, 2.3711352e-07, -6.5993836e-08, 3.1329666e-09, -1.6390885e-10, 9.0490838e-11, 5.0973906e-12, 1.0714459e-12, -3.1761927e-13, -3.6099197e-14, 5.439823e-15, -2.6183355e-16, 3.9044277e-17, -2.0940941e-19, -1.7744135e-19),
    13: (0.0, 2.6885318e-04, -1.0112951e-04, 1.4146503e-04, -6.6895881e-05, 2.3542587e-05, -4.2557659e-06, -5.4276345e-07, 3.79219e-07, -3.718762e-08, -8.3844534e-09, 1.7692189e-09, 3.7091146e-11, -2.9853401e-11, 1.0023394e-12, 2.2791973e-13, -1.365977e-14, -6.786169e-16, 5.1918944e-17),
    14: (0.0, 4.9327168e-04, -3.7547267e-04, 2.3159769e-04, -1.9724966e-05, -1.834847e-05, 5.3047345e-06, 3.6488021e-08, -2.022744e-07, 2.009408e-08, 2.7072678e-09, -5.2913184e-10, -4.3293031e-12, 5.4664788e-12, -1.8953565e-13, -2.3457025e-14, 1.3751861e-15, 2.6214104e-17, -2.1533542e-18),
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
