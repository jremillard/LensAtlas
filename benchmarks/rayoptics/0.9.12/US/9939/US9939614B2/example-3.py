"""US9939614B2/example-3: miniature camera lens, 6 elements, 4.13 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.13 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.54, 0.464, (1.5346, 56.1)),  # 1
    (4.314, 0.296, None),  # 2: stop
    (-8.838, 0.47, (1.5346, 56.1)),
    (-1.831, 0.047, None),
    (-2.295, 0.292, (1.6355, 23.9)),  # 5
    (-5.812, 1.039, None),
    (-53.057, 0.231, (1.5346, 56.1)),
    (13.648, 0.061, None),
    (85.665, 0.296, (1.5346, 56.1)),
    (2.489, 0.05, None),  # 10
    (2.627, 1.051, (1.6142, 26)),
    (2.995, 0.25, None),
    (0.0, 0.238, (1.5168, 64.2)),
    (0.0, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.935e-03, -9.117e-03, -1.112e-02, 1.177e-02, -3.881e-02, -3.388e-03, 1.51e-02),
    2: (0.0, -1.025e-02, -3.8e-02, 8.547e-03, -3.584e-02, 1.252e-02, 1.376e-02, 3.367e-02),
    3: (0.0, -8.189e-02, 1.798e-01, -5.324e-01, 5.535e-01, -4.665e-02, -8.08e-02, -4.768e-02),
    4: (0.0, -7.818e-03, -9.421e-02, 9.473e-02, -6.182e-02, 5.47e-02, -6.955e-03, -7.586e-02),
    5: (0.0, -2.114e-02, -8.287e-02, 1.22e-01, -1.202e-01, 6.902e-03, 1.668e-01, -2.063e-01),
    6: (0.0, -1.542e-02, 2.58e-02, -8.636e-04, 1.974e-02, -8.65e-03, -5.952e-03, 7.526e-03),
    7: (0.0, -5.532e-02, -2.35e-02, -3.188e-03, 4.416e-03, -1.616e-03, -2.003e-04, 2.989e-04),
    8: (0.0, -5.211e-02, -1.916e-02, -2.473e-03, 1.181e-03, 8.594e-04, 1.698e-04, -9.469e-05),
    9: (0.0, -4.723e-02, -1.893e-02, 1.185e-03, 3.15e-03, 7.818e-05, -2.134e-04, 1.42e-05),
    10: (0.0, -8.135e-02, 4.227e-03, 1.887e-03, -1.201e-05, -2.459e-05, -1.45e-05, 2.312e-07),
    11: (0.0, -9.707e-02, 1.566e-02, 2.515e-04, -1.913e-04, 4.065e-07, -2.711e-06, -8.073e-07),
    12: (0.0, -5.218e-02, 4.522e-03, 1.842e-05, -4.945e-06, -2.208e-06, -3.43e-07, 2.047e-08),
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
