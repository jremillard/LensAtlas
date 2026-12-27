"""US9746638B2/example-1: camera lens, 15 elements, 1 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.63204, 0.091, (2.001, 29.13)),  # 1
    (2.2647, 0.003, None),
    (0.53092, 0.042, (1.43875, 94.94)),
    (0.25894, 0.179, None),
    (-0.43611, 0.033, (1.72825, 28.46)),  # 5
    (0.97373, 0.003, None),
    (1.19506, 0.069, (1.741, 52.64)),
    (-0.36029, 0.036, None),
    (-0.27528, 0.033, (1.80518, 25.42)),
    (1.04268, 0.112, (1.91082, 35.25)),  # 10
    (-0.38714, 0.003, None),
    (-3.78334, 0.033, (1.6398, 34.47)),
    (-7.14791, 0.003, None),
    (1.6057, 0.033, (1.95375, 32.32)),
    (-5.97366, 0.003, None),  # 15
    (0.0, 0.082, None),  # 16: stop
    (-2.27046, 0.033, (1.89286, 20.36)),
    (-0.80135, 0.033, (1.881, 40.14)),
    (0.81707, 0.01, None),
    (-112209.5787, 0.033, (1.7432, 49.29)),  # 20
    (-2.64435, 0.65, None),
    (18.82478, 0.053, (1.43875, 94.94)),
    (-0.96415, 0.003, None),
    (4.56711, 0.035, (1.91082, 35.25)),
    (-2.64812, 0.003, None),  # 25
    (0.81084, 0.061, (1.497, 81.54)),
    (5.33412, 0.003, None),
    (0.52444, 0.034, (1.84666, 23.78)),
    (0.40902, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-53864616000000.0, 1.0712889e+01, 8.1918456e+01, -3.7482135e+02, 1.5318435e+04),
    21: (-100.124092, 9.7459703e+00, 1.1295672e+02, -8.8666278e+02, 2.7944816e+04),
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
