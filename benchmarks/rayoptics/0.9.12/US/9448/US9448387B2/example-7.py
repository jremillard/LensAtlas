"""US9448387B2/example-7: miniature camera lens, 6 elements, 4.3 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.3 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.481, 0.517, (1.5346, 56.1)),  # 1
    (-5.004, 0.131, None),  # 2: stop
    (-9.022, 0.717, (1.5346, 56.1)),
    (-1.978, 0.039, None),
    (-5.567, 0.281, (1.6355, 24)),  # 5
    (4.042, 0.577, None),
    (-2.352, 0.6, (1.6142, 26)),
    (-1.897, 0.092, None),
    (2.617, 0.705, (1.5346, 56.1)),
    (2.62, 0.458, None),  # 10
    (-12.894, 0.381, (1.5346, 56.1)),
    (3.288, 0.1, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.649, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.529e-02, -1.943e-03, -4.003e-02, 2.322e-02, 1.073e-02, -2.193e-02, 9.475e-03),
    2: (0.0, -2.363e-02, 2.586e-03, -2.887e-02, 1.906e-02, 2.767e-02, -5.102e-02, 2.631e-02),
    3: (0.0, 3.794e-02, -2.509e-02, 2.2e-02, -5.348e-02, 2.091e-02, -5.594e-03, 3.944e-03),
    4: (0.0, -1.782e-02, -2.103e-02, 2.501e-03, 2.279e-04, -1.102e-03, 8.723e-04, -7.985e-04),
    5: (0.0, -1.498e-01, 4.669e-02, 2.39e-02, -7.375e-04, 1.289e-02, -1.463e-02, 3.616e-03),
    6: (0.0, -9.326e-02, 3.885e-02, -1.429e-04, 1.505e-03, -7.099e-03, 6.277e-03, -2.019e-03),
    7: (0.0, 1.374e-01, -1.221e-01, 8.381e-02, -5.938e-02, 9.481e-03, 5.872e-03, -1.715e-03),
    8: (0.0, 3.155e-02, 1.808e-02, -1.385e-02, 1.194e-03, -1.112e-03, 2.761e-04, 2.848e-04),
    9: (0.0, -1.57e-01, 5.478e-02, -2.065e-02, 2.264e-03, -2.503e-04, 1.755e-04, -2.848e-05),
    10: (0.0, -1.209e-01, 2.828e-02, -8.362e-03, 9.025e-04, 2.104e-04, -5.16e-05, 2.613e-06),
    11: (0.0, -8.595e-02, 1.544e-02, 2.164e-04, 2.321e-05, -5.827e-05, 6.477e-06, -1.623e-07),
    12: (0.0, -9.589e-02, 2.497e-02, -3.648e-03, 1.962e-04, 8.815e-06, -1.715e-06, 6.812e-08),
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
