"""US9341822B2/example-5: miniature camera lens, 6 elements, 4.78 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.78 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.82, 0.391, (1.5346, 56.1)),  # 1
    (2.832, 0.101, None),  # 2: stop
    (3.266, 0.626, (1.5346, 56.1)),
    (-4.128, 0.03, None),
    (8.443, 0.25, (1.6355, 24)),  # 5
    (4.195, 1.266, None),
    (-2.233, 0.373, (1.5346, 56.1)),
    (-1.728, 0.01, None),
    (2.598, 0.518, (1.6142, 26)),
    (2.263, 0.425, None),  # 10
    (-2.612, 0.49, (1.5346, 56.1)),
    (-325.335, 0.04, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.803, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.756e-02, 6.966e-03, -6.001e-02, 4.784e-02, -9.244e-04, -1.503e-02, 5.154e-03),
    2: (0.0, -7.256e-02, -8.029e-02, -1.447e-02, 2.822e-02, 5.017e-02, -5.749e-02, 1.506e-02),
    3: (0.0, 5.347e-02, -6.03e-02, -1.115e-04, 7.713e-03, 2.072e-02, -1.472e-02, -2.467e-03),
    4: (0.0, 1.71e-02, -1.536e-03, 5.693e-03, -1.73e-02, 4.608e-03, -8.975e-04, -1.305e-03),
    5: (0.0, -1.388e-01, 2.945e-02, -1.784e-03, 5.741e-04, 1.364e-02, -9.545e-03, 2.093e-03),
    6: (0.0, -1.348e-01, 4.218e-02, -7.409e-04, 1.474e-03, -4.458e-03, 7.595e-03, -2.58e-03),
    7: (0.0, 1.215e-01, -9.862e-02, 7.588e-02, -7.883e-02, 5.363e-02, -2.323e-02, 4.465e-03),
    8: (0.0, 6.557e-02, 1.334e-02, -6.731e-03, 2.039e-03, -5.18e-03, 1.818e-03, 3.54e-05),
    9: (0.0, -1.767e-01, 3.036e-02, 3.829e-03, -7.507e-03, 1.041e-03, 1.348e-04, -4.949e-05),
    10: (0.0, -1.823e-01, 4.478e-02, -1.096e-02, 1.154e-03, 2.537e-04, -6.993e-05, 2.705e-06),
    11: (0.0, -9.793e-03, 1.721e-02, -3.29e-03, 5.562e-04, -7.907e-05, 2.557e-06, 3.473e-07),
    12: (0.0, -3.084e-02, 2.134e-02, -5.751e-03, 5.647e-04, 1.259e-05, -5.851e-06, 2.761e-07),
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
