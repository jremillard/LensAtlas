"""US12078781B2/example-1: camera lens, 9 elements, 30.85 mm, f/3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 30.85 / 3.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-49.89, 1.84, (1.88202, 37.22)),  # 1
    (15.0845, 2.75, None),
    (17.5672, 2.87, (1.92286, 18.9)),
    (-65.641, 3.84, None),
    (0.0, 4.2, None),  # 5: stop
    (-13.1524, 1.44, (1.9515, 29.83)),
    (-16.3514, 0.87, None),
    (-44.8434, 1.0, (1.95906, 17.47)),
    (26.2592, 6.14, (1.497, 81.54)),
    (-12.4075, 0.1, None),  # 10
    (523.8062, 4.63, (1.7725, 49.6)),
    (-15.0, 1.5, None),
    (35.0371, 0.7, (2.001, 29.13)),
    (15.2214, 12.24, None),
    (49.4355, 5.1, (2.1042, 17.02)),  # 15
    (-20.0772, 1.11, (2.0509, 26.94)),
    (32.4055, 21.81, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 0.000497, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.8700186e-04, -1.2524039e-05, 2.2144266e-07, -1.6569463e-09, -2.9686322e-11, 8.0926214e-13, -5.4871611e-15),
    2: (0.0, 4.956697e-04, -1.0689265e-05, 6.2146808e-08, 2.9213132e-09, -4.5072031e-11, -1.1534979e-12, 2.4153504e-14),
    6: (0.0, 3.4285346e-04, -7.5942044e-07, -8.4110416e-09, -2.4656423e-09, 2.5392972e-11, 1.3130562e-13, -5.3654e-16),
    7: (0.0, 5.0356942e-04, 8.3054269e-07, 1.139332e-08, -2.1888758e-09, 1.8267956e-11, 1.4751413e-13, -8.6852042e-19),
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
