"""US8477434B2/example-1: miniature camera lens, 4 elements, 4.747 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.747 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.975, 0.83, (1.5247, 56.2)),
    (-3.2, 0.08, None),
    (234.0, 0.283, (1.585, 29)),
    (1.8, 1.27, None),  # 5
    (-2.64, 0.46, (1.585, 29)),
    (-2.7, 0.01, None),
    (0.96, 0.45, (1.5247, 56.2)),
    (0.878, 0.7, None),
    (0.0, 0.303, (1.51633, 64.12)),  # 10
    (0.0, 0.976, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.535051, -3.584795e-02, -5.341548e-02, 2.682726e-02, -4.659743e-02, 0.0, 0.0, 0.0),
    3: (-31.02858, -7.981545e-02, -3.753298e-02, 7.692056e-02, -5.998601e-02, 0.0, 0.0, 0.0),
    4: (-9972116000000000000000000000000000000000.0, -6.158896e-02, -1.921885e-02, 1.090468e-01, -1.855461e-02, -4.523068e-02, 5.157794e-03, 0.0),
    5: (-7.153989, 4.468395e-02, 1.234487e-02, 2.65802e-02, -7.028294e-02, 1.641493e-01, -1.126544e-01, 0.0),
    6: (-65.58193, 6.384066e-02, -5.601949e-02, -1.598106e-03, -1.21843e-03, 9.26279e-05, 2.751785e-03, -1.141513e-03),
    7: (0.6705719, 9.609024e-02, -3.575929e-02, -1.039675e-02, 2.55604e-03, 1.189165e-03, 1.056894e-04, -1.310586e-04),
    8: (-3.914012, -8.747931e-02, 2.20924e-03, 3.555385e-03, -1.015133e-04, -4.368905e-05, -1.325858e-05, 2.258366e-06),
    9: (-2.979016, -1.045592e-01, 2.58363e-02, -3.520973e-03, 5.731589e-06, 4.469465e-05, -1.530316e-06, -1.856164e-07),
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
