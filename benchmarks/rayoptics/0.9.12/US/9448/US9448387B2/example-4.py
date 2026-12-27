"""US9448387B2/example-4: miniature camera lens, 6 elements, 4.81 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.81 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.003, 0.467, (1.5346, 56.1)),  # 1
    (-3.11, 0.054, None),  # 2: stop
    (-3.109, 0.536, (1.5346, 56.1)),
    (-2.013, 0.037, None),
    (-5.259, 0.263, (1.6355, 24)),  # 5
    (11.775, 1.52, None),
    (-4.054, 0.6, (1.6142, 26)),
    (-2.156, 0.05, None),
    (2.732, 0.403, (1.5346, 56.1)),
    (2.446, 0.561, None),  # 10
    (-4.624, 0.299, (1.5346, 56.1)),
    (3.817, 0.1, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.749, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -6.785e-02, -2.546e-02, -5.158e-02, 2.913e-02, 1.851e-02, -3.233e-03, -6.237e-03),
    2: (0.0, -4.128e-02, 2.09e-02, -2.933e-02, 1.718e-02, 3.764e-02, -4.577e-02, 1.311e-02),
    3: (0.0, 4.816e-02, 1.829e-03, 4.29e-02, -5.132e-02, 2.01e-02, -7.058e-03, -9.97e-05),
    4: (0.0, 4.722e-02, -5.688e-02, 1.907e-02, 4.455e-03, -1.312e-03, -4.132e-04, -1.302e-03),
    5: (0.0, -7.379e-02, 2.892e-02, 1.504e-02, -1.198e-03, 1.372e-02, -1.442e-02, 3.305e-03),
    6: (0.0, -8.338e-02, 4.79e-02, 1.388e-03, 4.645e-04, -8.286e-03, 6.082e-03, -1.545e-03),
    7: (0.0, 9.206e-03, -9.21e-02, 1.03e-01, -5.866e-02, 6.35e-03, 4.505e-03, -9.761e-04),
    8: (0.0, -2.031e-02, 2.042e-02, -1.129e-02, 2.128e-03, -8.758e-04, 1.371e-04, 5.36e-05),
    9: (0.0, -1.44e-01, 6.84e-02, -3.271e-02, 7.023e-03, -5.822e-04, 2.376e-05, -8.656e-06),
    10: (0.0, -1.131e-01, 2.256e-02, -8.356e-03, 1.036e-03, 2.169e-04, -5.279e-05, 2.337e-06),
    11: (0.0, -6.799e-02, 1.453e-02, 1.346e-04, 2.693e-05, -5.759e-05, 6.511e-06, -1.691e-07),
    12: (0.0, -8.5e-02, 2.551e-02, -3.947e-03, 2.234e-04, 9.589e-06, -1.807e-06, 6.41e-08),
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
