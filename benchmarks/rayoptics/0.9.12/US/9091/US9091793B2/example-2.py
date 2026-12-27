"""US9091793B2/example-2: miniature camera lens, 3 elements, 2.44 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.44 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06, None),  # 1: stop
    (1.13, 0.468, (1.5351, 56.1)),
    (-10.081, 0.347, None),
    (-1.466, 0.264, (1.6142, 26)),
    (2.827, 0.262, None),  # 5
    (0.685, 0.669, (1.5351, 56.1)),
    (1.166, 0.32, None),
    (0.0, 0.2, (1.5163, 64.1)),
    (0.0, 0.429, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1136, -1.96e-01, 4.231e-01, -6.682e+00, 1.496e+01, -2.252e+01, 0.0, 0.0),
    3: (0.0, -8.476e-01, 3.284e+00, -3.331e+01, 1.478e+02, -3.363e+02, 2.821e+02, 0.0),
    4: (0.0, -2.665e+00, 1.405e+01, -7.699e+01, 3.044e+02, -5.98e+02, 4.344e+02, 0.0),
    5: (-107.4, -3.256e+00, 1.698e+01, -6.174e+01, 1.548e+02, -2.073e+02, 1.132e+02, 0.0),
    6: (-5.416, -6.065e-01, 6.036e-01, -4.126e-01, 1.66e-01, -8.236e-02, 6.905e-02, -2.028e-02),
    7: (-2.206, -5.149e-01, 3.978e-01, -1.06e-01, -1.347e-01, 1.338e-01, -4.72e-02, 5.59e-03),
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
