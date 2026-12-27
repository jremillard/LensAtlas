"""US9778446B2/example-4: wide-angle lens, 9 elements, 3.67 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.67 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.3048, 0.6, (1.806098, 40.92)),  # 1
    (7.7106, 2.8, None),
    (576.9723, 0.3, (1.882023, 37.22)),
    (6.4631, 1.201, None),
    (10.0568, 1.7, (1.95906, 17.47)),  # 5
    (31.9652, 15.681, None),
    (0.0, 0.4, None),  # 7: stop
    (5.9856, 2.2, (1.7433, 49.33)),
    (36.0581, 0.1, None),
    (37.6079, 1.81, (1.592824, 68.63)),  # 10
    (-27.0306, 0.4, (1.72825, 28.46)),
    (5.9384, 1.124, None),
    (5.858, 1.655, (1.497103, 81.56)),
    (-26.2891, 0.834, None),
    (108.5764, 0.8, (1.820798, 42.71)),  # 15
    (16.769, 2.217, None),
    (40.8633, 1.7, (1.691002, 54.82)),
    (-12.5566, 5.518, None),
    (0.0, 0.8, (1.516798, 64.2)),
    (0.0, 0.50005, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 4.8799744e-04, 2.5110353e-05, 2.0697385e-05, -2.1429136e-05, 3.7940461e-06, -3.8051735e-08, -3.2595455e-09, -1.3217457e-08, 2.3367553e-09, -1.2292186e-10),
    4: (0.0, 4.8157555e-04, -4.8204751e-04, 1.3850209e-04, -9.3613867e-05, 1.6946569e-05, 1.0351187e-06, -6.0944155e-07, -5.7943464e-08, 3.3448197e-08, -2.930753e-09),
    8: (0.0, 0.0, -1.9033166e-04, 0.0, -9.0324463e-06, 0.0, 8.6724811e-07, 0.0, -3.35304e-08, 0.0, -1.623316e-09),
    13: (0.0, 0.0, -1.2692999e-04, 0.0, 9.7823565e-05, 0.0, -1.5340896e-05, 0.0, 2.5716684e-06, 0.0, -1.557291e-07),
    14: (0.0, 0.0, 1.3331035e-03, 0.0, 1.1370387e-04, 0.0, -1.1157298e-05, 0.0, 2.7039391e-06, 0.0, -1.8141152e-07),
    15: (0.0, 0.0, 6.142258e-04, 0.0, -2.6956282e-05, 0.0, -2.5835199e-07, 0.0, 9.947564e-08, 0.0, -4.832787e-09),
    16: (0.0, 0.0, 1.0483846e-03, 0.0, -3.5634155e-05, 0.0, 8.5031345e-07, 0.0, 2.6348966e-08, 0.0, -2.9592798e-09),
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
