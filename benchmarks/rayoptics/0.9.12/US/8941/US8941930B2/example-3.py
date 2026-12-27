"""US8941930B2/example-3: miniature camera lens, 3 elements, 1.5 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.5 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.949, 0.395, (1.5351, 56.1)),  # 1: stop
    (-39.146, 0.246, None),
    (-0.653, 0.242, (1.5351, 56.1)),
    (-0.727, 0.144, None),
    (0.777, 0.489, (1.5351, 56.1)),  # 5
    (0.618, 0.19, None),
    (0.0, 0.21, (1.5163, 64.1)),
    (0.0, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.83, 1.732e+00, -9.682e+00, 1.93e+01, 6.887e+01, -2.415e+02, 0.0, 0.0),
    2: (0.0, -3.94e-01, 1.553e+00, -4.154e+01, 1.418e+02, -1.844e+02, 0.0, 0.0),
    3: (-3.111, -1.856e-01, -3.083e+01, 3.817e+02, -2.283e+03, 8.087e+03, -1.621e+04, 1.263e+04),
    4: (0.0, -1.871e+00, 1.528e+01, -6.316e+01, 2.572e+02, -3.233e+02, -2.418e+02, 2.873e+02),
    5: (-19.51, -7.88e-01, 2.417e+00, -4.829e+00, 5.373e+00, -1.829e+00, -9.789e-01, 0.0),
    6: (-5.455, -5.256e-01, 9.534e-01, -1.069e+00, 2.983e-01, 4.627e-01, -3.888e-01, 7.672e-02),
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
