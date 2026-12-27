"""US8477435B2/example-2: miniature camera lens, 4 elements, 4.792 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.792 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.412, 0.8547, (1.5247, 56.2)),
    (-7.212, 0.05, None),
    (17.513, 0.3629, (1.6142, 26)),
    (1.677, 0.3525, None),  # 5
    (-3.289, 0.5835, (1.5247, 56.2)),
    (-3.326, 0.1084, None),
    (232.737, 1.3942, (1.5247, 56.2)),
    (-45.863, 0.4, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 1.0252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.7131351, -3.329571e-02, -3.025131e-02, 6.952348e-02, -9.09533e-02, 0.0, 0.0, 0.0),
    3: (70.04994, 2.254029e-03, 3.700801e-01, -3.337891e-01, -7.588148e-02, 0.0, 0.0, 0.0),
    4: (0.0, -8.123492e-02, 2.096769e-01, 1.582786e-01, -6.600632e-01, 0.0, 0.0, 0.0),
    5: (-0.9407782, -6.5438e-02, 3.124348e-01, -1.7475e-01, -3.055272e-02, 0.0, 0.0, 0.0),
    6: (0.0, -7.554145e-03, 1.039733e-01, -5.65882e-03, -2.544293e-02, -4.041081e-02, -1.234665e-02, 5.290247e-02),
    7: (-2.843598, 4.95093e-02, 3.078206e-02, -3.762001e-03, -4.647388e-03, -1.649726e-03, -1.839471e-04, 2.508097e-04),
    8: (0.0, -2.010199e-02, 4.65841e-03, -2.335303e-03, 6.661889e-04, 5.253883e-04, 5.670708e-05, -1.032293e-04),
    9: (-1000.0, -1.804855e-02, -1.196299e-02, 3.829191e-03, -5.848147e-04, -5.434352e-05, 1.414815e-05, -3.21505e-07),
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
