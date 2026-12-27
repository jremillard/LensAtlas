"""US9448386B2/example-6: miniature camera lens, 7 elements, 7.13 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 7.13 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.597, 1.224, (1.5346, 56.1)),  # 1
    (35.317, 0.065, None),  # 2: stop
    (9.798, 0.314, (1.6355, 24)),
    (4.606, 0.079, None),
    (6.48, 0.608, (1.5346, 56.1)),  # 5
    (26.388, 0.932, None),
    (-3.825, 0.433, (1.6355, 24)),
    (-4.241, 0.05, None),
    (31.262, 0.996, (1.6355, 24)),
    (19.771, 0.345, None),  # 10
    (4.466, 1.042, (1.5346, 56.1)),
    (5.654, 0.641, None),
    (6.499, 1.465, (1.6355, 24)),
    (3.706, 0.44, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 15
    (0.0, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.522e-03, 1.099e-04, -1.485e-04, -2.443e-06, -4.628e-07, -5.002e-08, 6.29e-09),
    2: (0.0, 1.27e-02, -1.462e-02, 5.167e-03, -9.139e-04, 5.237e-05, 5.812e-06, -7.369e-07),
    3: (0.0, 1.492e-02, -2.053e-02, 7.421e-03, -1.297e-03, 9.67e-05, 1.396e-06, -6.286e-07),
    4: (0.0, 5.576e-03, -1.267e-02, 3.43e-03, -3.536e-04, 6.974e-07, -6.692e-07, 1.037e-07),
    5: (0.0, 5.354e-03, -3.869e-03, 1.361e-03, -1.203e-04, -9.243e-08, 9.064e-07, -8.594e-08),
    6: (0.0, -2.753e-03, 7.228e-04, 9.74e-04, -3.408e-04, 2.629e-05, 4.9e-06, -9.518e-07),
    7: (0.0, -1.254e-02, 1.885e-03, 1.201e-05, -2.526e-05, -1.356e-05, 1.46e-06, 2.92e-07),
    8: (0.0, -1.071e-02, 2.269e-03, 9.876e-06, 8.8e-06, -5.499e-07, -1.706e-06, 7.008e-07),
    9: (0.0, -4.373e-03, -4.92e-04, 2.796e-05, -7.886e-06, -4.923e-08, 1.211e-07, -2.476e-08),
    10: (0.0, -7.245e-03, -1.221e-04, 6.054e-05, -3.833e-06, 2.039e-07, -2.213e-09, -1.144e-09),
    11: (0.0, -1.069e-02, -2.733e-06, 2.429e-06, 5.305e-07, -4.447e-09, 4.514e-10, -8.823e-11),
    12: (0.0, -5.109e-03, -3.704e-04, 3.505e-05, -1.697e-06, 3.443e-08, 1.225e-10, -1.46e-11),
    13: (0.0, -2.099e-02, 1.372e-03, -3.298e-05, -1.749e-08, 5.423e-09, 1.878e-11, 2.471e-12),
    14: (-5.732, -8.088e-03, 4.53e-04, -1.67e-05, 3.003e-07, 1.169e-08, -6.728e-10, 8.694e-12),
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
