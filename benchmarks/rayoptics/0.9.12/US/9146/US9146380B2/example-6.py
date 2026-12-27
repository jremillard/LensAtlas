"""US9146380B2/example-6: miniature camera lens, 7 elements, 8.93 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.93 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.683, 0.853, (1.5346, 56.1)),  # 1
    (-51.133, 0.069, None),
    (0.0, 0.111, None),  # 3: stop
    (7.88, 0.299, (1.6355, 24)),
    (3.682, 0.07, None),  # 5
    (4.594, 0.877, (1.5346, 56.1)),
    (-11.902, 1.028, None),
    (-3.035, 0.655, (1.6355, 24)),
    (-2.802, 0.03, None),
    (-42.999, 0.298, (1.6355, 24)),  # 10
    (14.098, 0.331, None),
    (9.201, 1.328, (1.5346, 56.1)),
    (7.097, 0.449, None),
    (12.009, 1.771, (1.5346, 56.1)),
    (4.382, 0.44, None),  # 15
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.782e-03, -1.177e-03, -1.175e-04, 4.13e-05, 3.467e-06, -1.766e-06, -9.763e-08),
    2: (0.0, 1.01e-02, -1.413e-02, 5.073e-03, -9.946e-04, 8.088e-05, -3.474e-06, 2.959e-07),
    4: (0.0, 1.775e-02, -2.06e-02, 7.347e-03, -1.405e-03, 8.285e-05, 2.845e-07, -1.14e-06),
    5: (0.0, 4.923e-03, -1.347e-02, 3.69e-03, -3.028e-04, -5.945e-05, -1.046e-05, 3.13e-06),
    6: (0.0, 5.43e-03, -3.288e-03, 1.168e-03, -6.284e-05, -1.431e-05, 1.804e-06, 3.837e-08),
    7: (0.0, -3.444e-03, 3.905e-04, 7.971e-04, -4.552e-04, 8.34e-05, 1.51e-05, -4.234e-06),
    8: (0.0, -8.809e-03, 1.883e-03, 1.021e-04, -2.569e-04, -2.58e-06, 1.061e-07, 2.437e-06),
    9: (0.0, -6.076e-03, 1.39e-03, -5.22e-05, 1.206e-05, -3.014e-05, -1.892e-06, 1.631e-06),
    10: (0.0, -8.118e-03, -9.568e-04, -6.6e-07, 7.759e-06, 1.983e-07, 1.37e-06, 1.286e-07),
    11: (0.0, -1.04e-02, -4.846e-04, 1.569e-04, 4.655e-06, 7.814e-07, 5.787e-08, -3.112e-09),
    12: (0.0, -1.719e-02, 3.869e-04, -7.549e-05, -3.876e-06, -6.834e-07, -2.606e-08, -3.026e-09),
    13: (0.0, -1.312e-02, 1.113e-04, 1.496e-05, -2.63e-06, -9.533e-08, 2.912e-09, 3.249e-10),
    14: (0.0, -2.466e-02, 1.435e-03, -2.603e-05, -7.716e-07, 3.384e-09, 3.45e-10, 2.218e-10),
    15: (-10.832, -8.158e-03, 4.589e-04, -1.305e-05, 1.129e-07, 1.019e-08, -5.212e-10, 6.303e-12),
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
