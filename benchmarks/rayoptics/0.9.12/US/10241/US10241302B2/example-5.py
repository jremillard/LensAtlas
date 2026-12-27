"""US10241302B2/example-5: miniature camera lens, 6 elements, 5.49 mm, f/2.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 5.49 / 2.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.287, 0.519, (1.5348, 55.7)),  # 1
    (27.158, 0.038, None),  # 2: stop
    (8.632, 0.779, (1.5348, 55.7)),
    (104.9, 0.046, None),
    (11.69, 0.247, (1.6503, 21.5)),  # 5
    (3.415, 0.642, None),
    (-7.379, 0.542, (1.6142, 25.6)),
    (-9.343, 0.503, None),
    (2.0, 0.481, (1.5348, 55.7)),
    (2.708, 0.941, None),  # 10
    (-2.855, 0.414, (1.5348, 55.7)),
    (-14.763, 0.1, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.544, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.793e-02, 7.178e-04, -8.124e-02, 1.294e-01, -1.213e-01, 5.877e-02, -1.138e-02),
    2: (0.0, -4.139e-02, 3.907e-03, -2.79e-02, 5.134e-02, -5.109e-02, 2.425e-02, -4.553e-03),
    3: (0.0, 1.045e-02, 3.201e-02, -2.796e-02, 5.62e-02, -5.726e-02, 2.699e-02, -5.298e-03),
    4: (0.0, 7.741e-03, -5.13e-02, 1.086e-01, -1.286e-01, 7.041e-02, -2.013e-02, 2.451e-03),
    5: (0.0, -1.031e-01, 4.931e-02, -2.892e-02, 2.893e-02, -1.453e-02, 4.166e-03, -7.346e-04),
    6: (0.0, -8.813e-02, 7.94e-02, -5.528e-02, 1.216e-03, 6.403e-02, -5.382e-02, 1.518e-02),
    7: (0.0, -5.052e-02, -1.158e-02, 2.845e-02, -6.309e-02, 4.081e-02, -1.279e-02, 2.917e-04),
    8: (0.0, -1.237e-01, 8.648e-02, -4.983e-02, 5.278e-03, 9.637e-03, -5.935e-03, 1.153e-03),
    9: (0.0, -2.241e-01, 8.108e-02, -4.82e-02, 2.106e-02, -5.895e-03, 7.952e-04, -3.267e-05),
    10: (0.0, -1.472e-01, 2.706e-02, -5.371e-03, 4.066e-04, 1.575e-04, -2.967e-05, 8.922e-07),
    11: (0.0, -3.244e-02, 5.627e-03, 5.941e-04, -2.23e-06, -2.509e-05, 2.29e-06, -2.102e-08),
    12: (0.0, -3.044e-02, 9.192e-03, -1.559e-03, 5.812e-05, 9.549e-06, -1.041e-06, 3.161e-08),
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
