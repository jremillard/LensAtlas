"""US8941772B2/embodiment-3: miniature camera lens, 4 elements, 1.74 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.74 / 2.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.86, 0.28, (1.5346, 56.16)),  # 1: stop
    (2.211, 0.115, None),
    (1.098, 0.2, (1.5346, 56.16)),
    (1.098, 0.202, None),
    (-1.502, 0.378, (1.5346, 56.16)),  # 5
    (-0.391, 0.02, None),
    (104.897, 0.261, (1.5346, 56.16)),
    (0.452, 0.12, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.415, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.025, 2.177e-01, -8.872e-01, -7.061e+00, -1.026e+01, 0.0, 0.0, 0.0),
    2: (-36.95, -1.379e+00, -2.551e+00, -4.31e+00, 5.293e+01, 0.0, 0.0, 0.0),
    3: (-11.04, -1.121e+00, -9.762e+00, -2.261e+00, 2.446e+02, 0.0, 0.0, 0.0),
    4: (1.544, -4.286e-01, -8.324e+00, 9.874e+00, 1.156e+02, -1.186e+02, 0.0, 0.0),
    5: (-25.62, 9.979e-02, -2.732e+00, 7.564e+01, -8.263e+02, 4.4e+03, -1.162e+04, 1.264e+04),
    6: (-3.943, -1.293e+00, 6.545e+00, -1.379e+01, 2.042e+01, 1.122e+02, -4.084e+02, 3.131e+02),
    7: (0.0, -1.6e+00, 2.889e+00, -1.195e+00, 8.953e-01, -1.774e+00, -2.413e+00, 3.475e+00),
    8: (-7.364, -1.251e+00, 3.134e+00, -6.197e+00, 8.038e+00, -6.68e+00, 3.234e+00, -7.514e-01),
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
