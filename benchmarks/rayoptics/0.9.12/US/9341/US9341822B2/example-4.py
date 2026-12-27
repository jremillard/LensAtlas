"""US9341822B2/example-4: miniature camera lens, 6 elements, 5.49 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 5.49 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.919, 0.311, (1.5346, 56.1)),  # 1
    (2.972, 0.059, None),  # 2: stop
    (3.227, 0.597, (1.5346, 56.1)),
    (-3.911, 0.03, None),
    (11.449, 0.25, (1.6355, 24)),  # 5
    (3.477, 1.824, None),
    (-2.256, 0.328, (1.5346, 56.1)),
    (-1.706, 0.01, None),
    (2.568, 0.52, (1.6142, 26)),
    (2.272, 0.42, None),  # 10
    (-2.623, 0.49, (1.5346, 56.1)),
    (-108.154, 0.04, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.915, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.446e-02, 2.265e-03, -6.239e-02, 4.824e-02, -3.062e-04, -1.524e-02, 4.143e-03),
    2: (0.0, -7.225e-02, -8.484e-02, -1.71e-02, 2.743e-02, 5.023e-02, -5.745e-02, 1.454e-02),
    3: (0.0, 4.777e-02, -5.361e-02, 1.061e-03, 6.257e-03, 1.947e-02, -1.491e-02, -2.018e-03),
    4: (0.0, 2.522e-02, -1.962e-03, 5.473e-03, -1.738e-02, 4.681e-03, -7.421e-04, -1.111e-03),
    5: (0.0, -1.372e-01, 2.81e-02, -1.443e-03, 9.473e-04, 1.368e-02, -9.705e-03, 1.879e-03),
    6: (0.0, -1.405e-01, 5.035e-02, -5.014e-04, 1.135e-04, -5.309e-03, 7.228e-03, -2.74e-03),
    7: (0.0, 1.023e-01, -8.409e-02, 7.439e-02, -7.942e-02, 5.363e-02, -2.355e-02, 4.053e-03),
    8: (0.0, 7.354e-02, 1.479e-02, -6.064e-03, 1.766e-03, -5.416e-03, 1.719e-03, 3.61e-06),
    9: (0.0, -1.471e-01, 3.398e-02, 2.887e-03, -7.167e-03, 1.329e-03, 2.112e-04, -5.826e-05),
    10: (0.0, -1.794e-01, 4.56e-02, -1.14e-02, 1.081e-03, 2.544e-04, -6.744e-05, 3.371e-06),
    11: (0.0, -1.18e-02, 1.648e-02, -3.28e-03, 5.656e-04, -7.795e-05, 2.67e-06, 3.494e-07),
    12: (0.0, -2.65e-02, 2.137e-02, -5.791e-03, 5.614e-04, 1.252e-05, -5.831e-06, 2.817e-07),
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
