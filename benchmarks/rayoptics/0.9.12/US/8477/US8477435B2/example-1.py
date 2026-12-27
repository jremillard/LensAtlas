"""US8477435B2/example-1: miniature camera lens, 4 elements, 4.792 mm, f/2.8. RayOptics 0.9.12.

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
    (1.42, 0.87, (1.5247, 56.2)),
    (-7.22, 0.05, None),
    (16.15, 0.316, (1.6142, 26)),
    (1.66, 0.382, None),  # 5
    (-3.06, 0.53, (1.5247, 56.2)),
    (-3.11, 0.08, None),
    (80.0, 1.489, (1.5247, 56.2)),
    (-24.0, 0.4, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 1.0924, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.7124138, -3.255467e-02, -3.345029e-02, 6.443935e-02, -8.410124e-02, 0.0, 0.0, 0.0),
    3: (76.5037, 6.319932e-03, 3.587828e-01, -3.390403e-01, -3.205488e-02, 0.0, 0.0, 0.0),
    4: (0.0, -7.977956e-02, 2.264327e-01, 1.561367e-01, -7.007116e-01, 0.0, 0.0, 0.0),
    5: (-0.7378725, -5.955688e-02, 3.026794e-01, -1.537807e-01, -8.573522e-02, 0.0, 0.0, 0.0),
    6: (0.0, 7.704037e-03, 9.406414e-02, -3.842276e-02, -2.456153e-02, 1.710539e-02, 4.229176e-02, -8.107767e-02),
    7: (-2.354755, 4.800647e-02, 3.015033e-02, -3.352903e-03, -4.870813e-03, -1.8744e-03, -3.102981e-04, 1.104519e-04),
    8: (0.0, -1.928571e-02, 7.510676e-03, -1.975988e-03, 4.959047e-04, 3.811335e-04, 1.738822e-05, -8.256141e-05),
    9: (-1000.0, -1.514598e-02, -1.263258e-02, 4.078326e-03, -5.722523e-04, -5.72876e-05, 1.467244e-05, 1.25768e-07),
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
