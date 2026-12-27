"""US10241302B2/example-2: miniature camera lens, 6 elements, 5.07 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 5.07 / 2.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.294, 0.523, (1.5348, 55.7)),  # 1
    (65.389, 0.168, None),  # 2: stop
    (-7.269, 0.589, (1.5348, 55.7)),
    (-3.165, 0.043, None),
    (12.655, 0.282, (1.6503, 21.5)),  # 5
    (3.098, 0.799, None),
    (89.212, 0.381, (1.6142, 25.6)),
    (-85.067, 0.377, None),
    (2.152, 0.647, (1.5348, 55.7)),
    (2.518, 0.48, None),  # 10
    (-2.909, 0.605, (1.5348, 55.7)),
    (-20.173, 0.1, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.692e-02, 9.316e-03, -8.017e-02, 1.22e-01, -1.226e-01, 6.307e-02, -1.235e-02),
    2: (0.0, -3.01e-02, -1.722e-02, -4.431e-03, 2.087e-02, -2.03e-02, 1.343e-02, -3.668e-03),
    3: (0.0, 3.456e-02, -1.087e-02, 9.471e-03, 1.704e-03, 1.842e-02, -1.623e-02, 3.47e-03),
    4: (0.0, 5.285e-02, -8.893e-02, 1.021e-01, -9.374e-02, 5.507e-02, -1.598e-02, 1.632e-03),
    5: (0.0, -1.652e-01, 5.051e-02, -3.245e-02, 3.253e-02, -1.103e-02, 1.493e-03, -9.939e-05),
    6: (0.0, -1.851e-01, 1.116e-01, -7.913e-02, 5.353e-02, -1.749e-02, 7.893e-04, 6.998e-04),
    7: (0.0, -1.136e-02, -3.66e-02, 7.062e-02, -8.119e-02, 3.936e-02, -9.096e-03, 5.715e-04),
    8: (0.0, -1.366e-01, 1.25e-01, -7.186e-02, 8.515e-03, 9.79e-03, -5.874e-03, 1.091e-03),
    9: (0.0, -2.5e-01, 9.359e-02, -4.967e-02, 2.134e-02, -7.284e-03, 1.113e-03, -5.552e-06),
    10: (0.0, -1.484e-01, 2.914e-02, -5.57e-03, 3.415e-04, 1.494e-04, -2.686e-05, 9.678e-07),
    11: (0.0, -2.392e-02, 6.575e-03, 1.564e-04, 8.575e-05, -3.812e-05, 3.225e-06, -4.24e-08),
    12: (0.0, -2.156e-02, 7.804e-03, -1.431e-03, 6.737e-05, 8.209e-06, -1.059e-06, 3.564e-08),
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
