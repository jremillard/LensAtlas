"""US8861095B2/example-1: miniature camera lens, 6 elements, 4.2 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.2 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.471, 0.741, (1.535, 56.1)),  # 1
    (-41.542, 0.023, None),  # 2: stop
    (7.688, 0.274, (1.6355, 24)),
    (2.282, 0.569, None),
    (-9.015, 0.336, (1.6355, 24)),  # 5
    (-10.214, 0.056, None),
    (-7.358, 0.369, (1.535, 56.1)),
    (-14.505, 0.045, None),
    (-6.877, 0.407, (1.535, 56.1)),
    (-5.636, 0.088, None),  # 10
    (1.899, 0.771, (1.535, 56.1)),
    (1.509, 0.2, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.739, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.471e-05, 2.081e-03, 1.807e-02, -7.882e-02, 9.308e-02, -4.401e-02, 0.0),
    2: (0.0, -4.05e-02, 1.641e-01, -2.787e-01, 1.737e-01, 1.68e-02, -5.626e-02, 0.0),
    3: (0.0, -8.966e-02, 2.901e-01, -5.618e-01, 7.291e-01, -5.072e-01, 1.446e-01, 0.0),
    4: (0.0, -2.732e-02, 1.022e-01, -1.233e-01, 4.211e-01, -5.788e-01, 3.509e-01, 0.0),
    5: (0.0, -4.663e-02, -3.118e-01, 5.053e-01, -6.105e-01, 5.949e-01, -2.568e-01, 0.0),
    6: (0.0, -4.837e-02, -1.934e-01, 2.493e-01, -7.491e-02, 0.0, 0.0, 0.0),
    7: (0.0, -2.898e-01, 5.505e-01, -4e-01, 1.407e-01, -2.086e-02, 0.0, 0.0),
    8: (0.0, -3.946e-01, 7.716e-01, -8.063e-01, 5.242e-01, -2.067e-01, 4.482e-02, -4.122e-03),
    9: (0.0, 3.005e-01, -3.073e-01, 1.09e-01, -1.396e-02, 2.132e-03, -1.119e-03, 1.661e-04),
    10: (0.0, 3.418e-01, -2.946e-01, 1.103e-01, -1.433e-02, -4.78e-03, 1.983e-03, -1.984e-04),
    11: (-0.7791, -2.718e-01, 1.638e-01, -6.543e-02, 1.101e-02, 2.571e-04, -2.639e-04, 1.996e-05),
    12: (-6.551, -8.91e-02, 2.743e-02, -4.841e-03, -1.927e-03, 1.152e-03, -2.096e-04, 1.322e-05),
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
