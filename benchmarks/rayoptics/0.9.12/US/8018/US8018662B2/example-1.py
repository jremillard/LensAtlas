"""US8018662B2/example-1: miniature camera lens, 3 elements, 2.755 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.755 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.099, 0.435, (1.5247, 56.2)),
    (8.682, 0.4495, None),
    (-1.298, 0.28, (1.6142, 26)),
    (38.578, 0.2975, None),  # 5
    (0.725, 0.592, (1.5247, 56.2)),
    (1.161, 0.5, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.06426815, -1.27498e-01, 6.576042e-01, -5.443474e+00, 1.378558e+01, -1.817097e+01, 0.0, 0.0),
    3: (0.0, -4.730207e-01, 2.729801e+00, -2.311784e+01, 8.432159e+01, -1.630665e+02, 1.246037e+02, 0.0),
    4: (0.0, -1.875961e+00, 9.379379e+00, -4.552163e+01, 1.617128e+02, -3.228141e+02, 2.782329e+02, 0.0),
    5: (0.0, -2.729579e+00, 1.217701e+01, -3.960113e+01, 8.828174e+01, -1.066584e+02, 5.491539e+01, 0.0),
    6: (-4.497677, -5.32388e-01, 5.053916e-01, -3.236248e-01, 1.009636e-01, -2.676717e-02, 3.325881e-02, -1.183349e-02),
    7: (-1.96154, -4.587839e-01, 2.802953e-01, -5.856463e-02, -8.315868e-02, 6.737552e-02, -1.961982e-02, 1.919878e-03),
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
