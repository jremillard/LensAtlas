"""US11460679B2/example-1: wide-angle lens, 5 elements, 1.08 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.08 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.9473, 1.3948, (1.773, 49.61)),  # 1
    (2.3756, 2.5027, None),
    (28.0, 0.7, (1.535, 56.11)),
    (1.5666, 0.7921, None),
    (30.0, 1.0696, (1.921, 23.95)),  # 5
    (-4.63, 1.2183, None),
    (0.0, 0.5329, None),  # 7: stop
    (2.5433, 1.3537, (1.535, 56.11)),
    (-1.0271, 0.0574, None),
    (-0.8533, 0.4, (1.661, 20.37)),  # 10
    (-1.5567, 0.2, None),
    (0.0, 0.61, (1.517, 64.17)),
    (0.0, 2.0724, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.184689e-02, 7.060004e-03, -1.015862e-03, -9.389348e-05, 5.556759e-05, -5.239444e-06, 0.0),
    4: (0.0, -5.726524e-02, 9.18317e-03, -3.780539e-02, 5.539706e-02, -4.48354e-02, 1.755587e-02, -2.770964e-03),
    8: (0.0, -1.579708e-02, 8.343853e-02, -2.701603e-01, 3.816636e-01, -3.037554e-01, 1.148534e-01, -1.531802e-02),
    9: (-0.5, 1.950291e-01, -1.188862e-01, 1.213196e-01, -5.122357e-02, 1.747603e-03, 3.586992e-03, 0.0),
    10: (-0.945, 2.371644e-01, -2.059529e-01, 3.070683e-01, -2.391139e-01, 9.720229e-02, -1.630792e-02, 0.0),
    11: (-0.7536689, 1.052116e-01, -1.573902e-02, -3.855032e-03, 7.793506e-02, -9.097115e-02, 4.515388e-02, -8.611452e-03),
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
