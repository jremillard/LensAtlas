"""US9448386B2/example-4: miniature camera lens, 7 elements, 7.6 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 7.6 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.529, 1.317, (1.5346, 56.1)),  # 1
    (33.438, 0.049, None),  # 2: stop
    (7.726, 0.342, (1.6355, 24)),
    (4.706, 0.102, None),
    (7.886, 0.619, (1.5346, 56.1)),  # 5
    (34.516, 0.927, None),
    (-3.697, 0.503, (1.6355, 24)),
    (-4.776, 0.05, None),
    (48.982, 1.083, (1.6355, 24)),
    (24.422, 0.297, None),  # 10
    (4.582, 1.054, (1.5346, 56.1)),
    (5.774, 0.608, None),
    (7.279, 1.416, (1.6355, 24)),
    (3.697, 0.44, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 15
    (0.0, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.152e-03, 1.571e-04, -1.329e-04, -2.775e-06, -6.955e-07, -9.756e-08, 2.094e-08),
    2: (0.0, 1.297e-02, -1.458e-02, 5.172e-03, -9.133e-04, 5.234e-05, 5.794e-06, -7.303e-07),
    3: (0.0, 1.428e-02, -2.06e-02, 7.409e-03, -1.297e-03, 9.705e-05, 1.548e-06, -5.924e-07),
    4: (0.0, 5.601e-03, -1.275e-02, 3.424e-03, -3.521e-04, 1.209e-06, -5.725e-07, 1.186e-07),
    5: (0.0, 6.052e-03, -3.836e-03, 1.352e-03, -1.24e-04, -5.95e-07, 9.22e-07, -5.702e-08),
    6: (0.0, -3.13e-03, 6.224e-04, 9.555e-04, -3.405e-04, 2.696e-05, 5.073e-06, -9.22e-07),
    7: (0.0, -1.157e-02, 1.845e-03, -2.713e-06, -2.778e-05, -1.401e-05, 1.382e-06, 2.677e-07),
    8: (0.0, -1.124e-02, 2.411e-03, 9.544e-06, 5.236e-06, -1.552e-06, -1.909e-06, 6.714e-07),
    9: (0.0, -4.523e-03, -5.47e-04, 2.81e-05, -1.175e-05, -7.069e-07, 8.915e-08, -1.659e-08),
    10: (0.0, -5.602e-03, -1.464e-04, 5.674e-05, -4.007e-06, 2.015e-07, -1.075e-09, -8.115e-10),
    11: (0.0, -1.161e-02, 3.886e-05, 3.992e-06, 5.577e-07, -4.023e-09, 4.113e-10, -9.561e-10),
    12: (0.0, -5.729e-03, -3.82e-04, 3.626e-05, -1.64e-06, 3.512e-08, 8.914e-11, -1.691e-11),
    13: (0.0, -2.061e-02, 1.38e-03, -3.293e-05, -1.823e-08, 5.235e-09, 1.298e-11, 2.274e-12),
    14: (-7.048, -8.102e-03, 4.452e-04, -1.654e-05, 3.003e-07, 1.157e-08, -6.759e-10, 8.719e-12),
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
