"""US9541730B2/example-5: miniature camera lens, 7 elements, 5.58 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.58 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.975, 0.875, (1.5346, 56.1)),  # 1: stop
    (21.088, 0.056, None),
    (64.594, 0.3, (1.6355, 24)),
    (7.407, 0.425, None),
    (-36.756, 0.518, (1.6355, 24)),  # 5
    (71.409, 0.204, None),
    (-13.891, 0.481, (1.5346, 56.1)),
    (-4.859, 0.138, None),
    (12.382, 0.51, (1.6355, 24)),
    (6.912, 0.224, None),  # 10
    (27.816, 0.601, (1.5346, 56.1)),
    (8.508, 0.231, None),
    (7.135, 0.995, (1.5346, 56.1)),
    (3.387, 0.2, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.576, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.278e-04, -1.403e-03, -4.651e-04, -1.011e-03, 7.232e-04, -2.463e-04, -2.287e-04),
    2: (0.0, -6.203e-02, 3.291e-02, -2.6e-03, -4.935e-03, -1.725e-03, 1.706e-04, 4.54e-04),
    3: (0.0, -6.75e-02, 6.133e-02, -8.453e-03, -5.173e-03, -9.866e-04, 6.041e-04, 4.871e-04),
    4: (0.0, -1.742e-02, 3.662e-02, -2.816e-03, -2.223e-03, 1.767e-03, 6.276e-04, 1.073e-04),
    5: (0.0, -4.626e-02, 6.154e-03, 4.691e-03, 2.075e-03, 5.021e-04, -1.188e-04, -2.322e-05),
    6: (0.0, -4.184e-02, 4.595e-03, 6.699e-03, 3.035e-04, -7.876e-05, 2.209e-04, 1.587e-05),
    7: (0.0, -3.634e-03, -3.239e-03, 6.387e-03, -2.848e-04, -3.207e-03, 1.763e-03, -2.88e-04),
    8: (0.0, 1.463e-02, 7.468e-03, -1.421e-03, -3.737e-03, 2.61e-03, -6.962e-04, 6.206e-05),
    9: (0.0, -1.642e-02, -2.897e-03, -2.927e-03, -1.681e-04, 7.413e-04, -2.229e-04, 2.081e-05),
    10: (0.0, -2.26e-02, -1.11e-03, -2.878e-05, 1.538e-05, 1.588e-05, 2.34e-06, -6.326e-07),
    11: (0.0, -2.844e-02, 1.759e-03, 1.481e-04, 1.121e-05, 1.397e-06, 2.517e-07, -1.012e-07),
    12: (0.0, -6.661e-03, -6.014e-04, -6.966e-06, 3.555e-06, -6.631e-08, -1.04e-07, 1.185e-08),
    13: (0.0, -3.493e-02, 8.293e-03, -1.304e-03, 1.039e-04, -1.2e-05, 1.657e-06, -7.841e-08),
    14: (0.0, -4.589e-02, 8.687e-03, -1.777e-03, 2.358e-04, -2.035e-05, 9.675e-07, -1.964e-08),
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
