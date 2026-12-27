"""US10036875B2/example-6: miniature camera lens, 5 elements, 1.67 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.2989, 0.3215, (1.54, 56.1)),  # 1
    (-2.483, 0.0531, None),
    (0.7789, 0.2636, (1.64, 23.3)),
    (0.8569, 0.1709, None),
    (0.0, 0.03, None),  # 5: stop
    (3.561, 0.4656, (1.54, 56.1)),
    (-0.8703, 0.5722, None),
    (-0.3025, 0.21, (1.64, 23.3)),
    (-0.4816, 0.03, None),
    (1.412, 0.6696, (1.54, 56.1)),  # 10
    (-16.5397, 0.24, None),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.1255, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-16.2218, 2.5083e-01, -2.3331e-01, 1.575e-01, -3.9461e-02, -2.8139e-03, -1.7452e-03, 2.5934e-03),
    2: (0.0, 6.0009e-01, -9.7681e-01, 1.1545e+00, -5.6688e-01, -3.9494e-02, 2.597e-02, 8.1483e-02),
    3: (-3.3792, -3.7003e-02, 3.6123e-01, -1.0351e+01, 3.3232e+01, -3.5384e+01, 1.9164e+00, -2.8148e-06),
    4: (-1.6601, -2.4516e-01, 2.0581e+00, -1.3966e+01, 6.9647e+01, 1.4878e-08, 3.2268e-10, 3.4509e-11),
    6: (0.0, -9.375e-03, 1.5002e-01, -2.9517e+00, 7.7062e+00, 4.2422e-08, 5.8789e-09, 1.0056e-09),
    7: (-4.1503, -9.4153e-01, 4.3264e-01, -1.8191e+00, -2.1463e+00, -2.8274e-06, -1.3005e-06, -1.6417e-08),
    8: (-1.7958, -2.8277e+00, 8.898e+00, -1.5691e+01, 1.3839e+01, -8.3534e+00, 2.6339e-06, 1.2188e-06),
    9: (-1.0211, -1.8884e-01, 1.2433e+00, 5.4653e-02, -5.5806e-01, -3.1336e-01, -1.9299e-01, 6.1924e-01),
    10: (-25.5325, 1.477e-02, -1.1684e-01, 4.9459e-02, -2.7703e-02, 8.5817e-03, 4.9662e-04, -1.2171e-06),
    11: (19.9082, 8.5565e-02, -8.3703e-02, -1.1333e-02, 8.2509e-03, -3.1491e-06, 1.838e-05, -1.7119e-04),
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
