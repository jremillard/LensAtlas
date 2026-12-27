"""US10302918B2/example-1: miniature camera lens, 6 elements, 1.05 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.05 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.6, 1.3, (1.58913, 61.25)),  # 1
    (3.728, 1.573, None),
    (6.998, 0.565, (1.54442, 56)),
    (1.009, 1.542, None),
    (22.268, 1.9, (1.64, 23.5)),  # 5
    (-3.454, 0.09, None),
    (0.0, 0.65, None),  # 7: stop
    (3.319, 1.253, (1.54442, 56)),
    (-1.355, 0.04, None),
    (-1.706, 0.48, (1.64, 23.5)),  # 10
    (2.47, 0.04, None),
    (1.889, 1.469, (1.54442, 56)),
    (-2.54, 0.172, None),
    (0.0, 1.0, (1.517, 64.2)),
    (0.0, 1.06, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (4.3154, 1.1015e-02, -4.677e-03, 5.046e-04, -2.6017e-05, 0.0, 0.0, 0.0),
    4: (-1.0548, 1.1462e-01, 3.2649e-02, -2.506e-03, -1.9729e-03, 6.5523e-03, -4.4618e-03, 0.0),
    5: (1.0357, -9.0839e-03, 1.4807e-02, -1.9892e-02, 8.8515e-03, -1.537e-03, -6.1087e-04, 0.0),
    6: (-0.42476, -1.2958e-02, -1.8807e-02, 6.6874e-02, -1.2507e-01, 1.2949e-01, -7.0636e-02, 1.5776e-02),
    8: (-3.9816, -5.6676e-03, -2.3305e-02, 2.4803e-02, -4.5051e-02, 3.1194e-02, -1.119e-02, 0.0),
    9: (-0.57721, 1.2233e-02, 5.4986e-03, 4.3862e-03, -2.6441e-02, 2.8888e-02, -1.0875e-02, 0.0),
    10: (-1.4118, 1.4062e-02, -6.0693e-02, 3.6215e-02, -1.4884e-03, -7.7638e-04, 0.0, 0.0),
    11: (-0.99106, 4.1967e-03, -3.7657e-02, 3.3146e-02, -1.3882e-02, 2.3377e-03, 0.0, 0.0),
    12: (-5.0, -1.6943e-02, 3.8994e-03, 2.1169e-03, -1.0773e-03, 1.4682e-04, 0.0, 0.0),
    13: (-0.37308, -2.7541e-02, 9.288e-03, -2.9392e-03, 7.2335e-04, 0.0, 0.0, 0.0),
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
