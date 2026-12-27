"""US9146380B2/example-4: miniature camera lens, 7 elements, 7.35 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.35 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.284, 1.097, (1.5346, 56.1)),  # 1
    (-41.278, -0.061, None),
    (0.0, 0.104, None),  # 3: stop
    (16.339, 0.299, (1.6355, 24)),
    (6.448, 0.078, None),  # 5
    (15.586, 0.602, (1.5346, 56.1)),
    (-30.644, 0.812, None),
    (-3.447, 0.534, (1.6355, 24)),
    (-3.472, 0.034, None),
    (-44.466, 0.887, (1.6355, 24)),  # 10
    (14.579, 0.392, None),
    (7.094, 1.189, (1.5346, 56.1)),
    (5.783, 0.373, None),
    (9.726, 1.627, (1.5346, 56.1)),
    (4.323, 0.44, None),  # 15
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.328, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.169e-03, -4.078e-04, -3.491e-04, -2.123e-05, 2.61e-07, 6.742e-07, 1.211e-07),
    2: (0.0, 1.162e-02, -1.409e-02, 5.302e-03, -9.313e-04, 7.885e-05, -7.132e-06, 2.874e-07),
    4: (0.0, 1.251e-02, -1.964e-02, 7.896e-03, -1.291e-03, 8.829e-05, -2.178e-06, -3.084e-06),
    5: (0.0, 7.229e-03, -1.23e-02, 3.715e-03, -2.866e-04, -3.531e-05, -1.328e-05, -6.873e-07),
    6: (0.0, 1.555e-02, -2.281e-03, 1.218e-03, -3.654e-05, -1.982e-05, -2.664e-06, -1.933e-06),
    7: (0.0, -1.141e-03, 1.452e-03, 7.45e-04, -5.151e-04, 7.445e-05, 9.947e-06, -5.225e-06),
    8: (0.0, -1.467e-02, 1.999e-03, 4.477e-05, -2.515e-04, 5.378e-06, 3.933e-06, 8.021e-07),
    9: (0.0, -7.606e-03, 2.109e-03, 2.004e-04, 2.437e-05, -2.679e-05, 3.037e-07, 3.357e-06),
    10: (0.0, -9.676e-03, -1.147e-03, -9.354e-05, -6.363e-06, -1.932e-06, 5.625e-07, -3.675e-07),
    11: (0.0, -9.125e-03, -7.163e-04, 1.216e-04, 2.175e-06, 1.429e-07, -5.588e-08, -2.586e-09),
    12: (0.0, -1.277e-02, -2.629e-04, -4.583e-07, 2.11e-06, 4.167e-07, 2.44e-08, -4.222e-09),
    13: (0.0, -1.036e-02, -1.347e-04, 2.262e-05, -7.439e-07, -2.085e-08, 7.659e-10, 6.534e-11),
    14: (0.0, -1.971e-02, 1.286e-03, -2.255e-05, -2.662e-07, -1.014e-10, 4.672e-11, 1.067e-11),
    15: (-5.53, -8.68e-03, 4.453e-04, -1.374e-05, 1.561e-07, 1.084e-08, -5.127e-10, 6.326e-12),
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
