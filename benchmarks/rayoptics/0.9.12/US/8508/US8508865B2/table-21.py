"""US8508865B2/table-21: miniature camera lens, 4 elements, 3.329 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.329 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.592, 0.564, (1.544, 56.1)),
    (-5.762, 0.053, None),
    (42.135, 0.316, (1.64, 23.4)),
    (2.374, 0.767, None),  # 5
    (-2.179, 0.492, (1.544, 56.1)),
    (-0.907, 0.11, None),
    (2.701, 0.441, (1.544, 56.1)),
    (0.889, 0.5, None),
    (0.0, 0.3, (1.517, 64.17)),  # 10
    (0.0, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.63815, 9.4466e-03, -7.3373e-03, -4.9611e-02, -2.8483e-02, 0.0),
    3: (-179.01, -1.2458e-02, -9.2264e-02, 7.2402e-02, -1.4473e-01, 0.0),
    4: (0.0, 9.1625e-02, -2.7859e-01, 4.4349e-01, -2.8324e-01, 0.0),
    5: (3.6841, 1.0454e-02, -1.5106e-01, 2.9154e-01, -1.6937e-01, 0.0),
    6: (-0.67099, 1.8272e-02, -1.2868e-01, 1.1018e-01, -7.8183e-02, 2.2703e-02),
    7: (-4.1203, -1.238e-01, 3.3845e-02, -1.7766e-03, 2.1553e-02, -3.7712e-03),
    8: (0.42483, -2.0982e-01, 6.7191e-02, 5.8575e-03, -8.1374e-03, 1.2226e-03),
    9: (-5.7083, -1.2605e-01, 5.1304e-02, -1.6844e-02, 3.4223e-03, -3.4031e-04),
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
