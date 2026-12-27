"""US10274699B1/embodiment-2: miniature camera lens, 6 elements, 4.204 mm, f/5.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.204 / 5.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.768, None),  # 1: stop
    (2.579, 0.633, (1.4974, 56.04)),
    (3.306, 0.098, None),
    (2.387, 0.379, (1.95, 70)),
    (4.036, 0.361, None),  # 5
    (-41.479, 0.374, (1.676132, 24.26)),
    (-41.479, 0.167, None),
    (-2.772, 0.767, (1.480228, 70)),
    (-1.702, 0.106, None),
    (-3.898, 0.437, (1.64277, 25)),  # 10
    (-5.276, 0.27, None),
    (2.197, 0.743, (2.057878, 34.89)),
    (1.335515, 0.567, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.542, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.7624e-01, -2.0004142e-02),
    3: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -8.0212e+00, -9.5674e-02),
    4: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -4.6532e+00, -8.329667e-03),
    5: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.2434e+01, -4.9040532e-02),
    6: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.3712e+03, -7.9717655e-02),
    7: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -5.1473e+02, -2.808545e-02),
    8: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.3012e+00, 1.7645008e-02),
    9: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.4984e-01, -2.652391e-03),
    10: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.8625e+01, 7.857159e-02),
    11: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.0224e+01, -1.014476e-01),
    12: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.6308e+01, -1.014476e-01),
    13: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.0656e+01, -1.366642e-01),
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
