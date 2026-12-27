"""US9063318B2/example-2: miniature camera lens, 7 elements, 4.57 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.57 / 1.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.953, 0.411, (1.5346, 56.16)),  # 1
    (2.225, 0.346, None),
    (0.0, -0.31, None),  # 3: stop
    (2.745, 0.864, (1.5346, 56.16)),
    (-4.089, 0.025, None),  # 5
    (2.662, 0.29, (1.6355, 23.911)),
    (1.191, 0.257, None),
    (10.737, 0.404, (1.5346, 56.16)),
    (-6.667, 0.541, None),
    (-2.006, 0.472, (1.6355, 23.911)),  # 10
    (-2.227, 0.025, None),
    (2.562, 0.393, (1.5438, 55.57)),
    (5.661, 0.5, None),
    (-4.423, 0.301, (1.5438, 55.57)),
    (4.284, 0.06, None),  # 15
    (0.0, 0.3, (1.5168, 64.198)),
    (0.0, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.588e-02, -1.344e-02, 3.083e-03, -7.891e-03, 3.747e-03, -5.404e-04, -7.675e-06),
    2: (0.0, -3.045e-02, -1.724e-02, -1.075e-03, 3.276e-04, 2.744e-04, 7.486e-05, -5.309e-05),
    4: (0.0, 1.627e-02, -3.376e-03, 6.697e-03, -3.162e-04, -3.939e-04, 4.678e-05, 3.204e-05),
    5: (0.0, 8.497e-02, -3.529e-02, 4.166e-03, 5.606e-03, -2.26e-03, 2.208e-04, -5.373e-06),
    6: (-23.99, -7.432e-02, 5.948e-03, 8.369e-03, -2.317e-04, -5.54e-04, -7.923e-06, -9.315e-09),
    7: (-4.941, 4.462e-03, -2.683e-02, 2.167e-02, 3.019e-03, -8.594e-03, 4.813e-03, -7.587e-09),
    8: (0.0, 1.333e-01, -2.718e-02, -2.275e-02, 4.214e-03, 7.364e-03, -3.03e-03, 0.0),
    9: (0.0, 1.166e-01, 8.934e-03, -2.356e-02, 6.432e-03, 8.451e-05, -3.635e-04, 0.0),
    10: (0.0, 1.762e-01, -1.184e-01, 4.596e-02, -5.69e-03, -1.236e-03, 1.522e-04, 5.674e-09),
    11: (-1.532, 2.971e-02, -2.115e-02, -2.925e-04, 3.66e-03, -2.149e-04, 2.478e-05, -1.107e-04),
    12: (-14.19, -1.16e-02, -3.634e-02, 7.211e-03, 3.787e-04, -5.306e-05, -2.594e-05, -5.533e-06),
    13: (0.0, 6.647e-03, -4.47e-02, 1.442e-02, -2.277e-03, 1.607e-04, 1.246e-06, 6.751e-07),
    14: (2.05, -4.529e-02, 1.102e-02, 7.039e-04, -8.623e-05, -2.641e-05, 2.578e-07, 4.09e-07),
    15: (-25.17, -5.781e-02, 1.019e-02, -6.975e-04, 1.016e-05, -3.909e-06, -1.033e-06, 1.969e-07),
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
