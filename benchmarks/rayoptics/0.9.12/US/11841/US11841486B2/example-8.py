"""US11841486B2/example-8: camera lens, 12 elements, 51.521 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 51.521 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1250.0, 2.4, (1.50911, 53.29)),  # 1
    (58.56667, 12.004, None),
    (63.53662, 10.3, (1.55032, 75.5)),
    (-324.18577, 1.01, None),
    (91.24308, 4.145, (1.55032, 75.5)),  # 5
    (237.79601, 0.2, None),
    (41.36102, 10.25, (1.59282, 68.62)),
    (108.29456, 0.2, None),
    (35.06677, 7.9, (2.00069, 25.46)),
    (76.31696, 0.806, None),  # 10
    (90.22442, 1.5, (1.7888, 28.43)),
    (28.87926, 2.968, None),
    (53.65263, 1.5, (1.89286, 20.36)),
    (23.13445, 7.0, None),
    (0.0, 11.0, None),  # 15: stop
    (-16.70584, 1.943, (1.68948, 31.02)),
    (-24.50468, 0.2, None),
    (44.48608, 6.995, (1.883, 39.22)),
    (-26.79392, 1.11, (1.71036, 29.48)),
    (33.02652, 1.005, None),  # 20
    (48.60027, 9.237, (1.8515, 40.78)),
    (-19.88726, 1.21, (1.56738, 42.37)),
    (-131.23867, 15.401, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    16: (0.0, 7.057038e-05, 1.9198543e-05, -3.3289534e-06, -9.0333134e-08, 9.0099971e-08, -4.1396511e-09, -1.4390577e-09, 1.2641084e-10, 1.3445189e-11, -1.7282916e-12, -6.2059351e-14, 1.2881202e-14, 2.3758855e-17, -5.0325955e-17, 9.0421501e-19, 8.0548323e-20, -2.471798e-21),
    17: (0.0, 6.6014243e-05, 1.9606733e-05, -4.2582967e-06, 1.4153915e-07, 9.0936965e-08, -1.1106603e-08, -8.1411034e-10, 1.9638299e-10, 1.0722851e-12, -1.7929595e-12, 3.9257132e-14, 9.2275563e-15, -3.3269509e-16, -2.5409216e-17, 1.1130994e-18, 2.9170042e-20, -1.3898997e-21),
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
