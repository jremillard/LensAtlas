"""USRE46066E/example-2: miniature camera lens, 5 elements, 3.77 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.77 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.493, 0.556, (1.5346, 56)),  # 1: stop
    (14.784, 0.056, None),
    (4.729, 0.3, (1.6142, 25.6)),
    (2.007, 0.397, None),
    (108.743, 0.421, (1.5346, 56)),  # 5
    (-14.924, 0.476, None),
    (-5.091, 0.36, (1.5346, 56)),
    (-5.369, 0.05, None),
    (1.418, 0.698, (1.5346, 56)),
    (1.165, 0.23, None),  # 10
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.678, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.255e-03, -4.129e-02, 1.132e-01, -1.049e-01, 0.0, 0.0, 0.0),
    2: (0.0, -2.825e-01, 7.723e-01, -9.44e-01, 3.726e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.734e-01, 1.044e+00, -1.323e+00, 6.032e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.717e-01, 5.707e-01, -6.998e-01, 3.844e-01, 0.0, 0.0, 0.0),
    5: (0.0, -2.054e-01, 1.713e-01, -1.914e-01, 1.958e-01, -3.96e-02, -7.774e-02, 7.858e-02),
    6: (0.0, -1.524e-01, 7.643e-02, -2.748e-01, 4.993e-01, -4.129e-01, 1.599e-01, -1.368e-02),
    7: (0.0, 3.64e-01, -4.616e-01, 3.053e-01, -1.136e-01, -4.529e-03, 1.468e-02, -2.504e-03),
    8: (0.0, 7.91e-02, 3.361e-02, -7.125e-02, 3.114e-02, -7.641e-03, 1.611e-03, -2.105e-04),
    9: (-1.185, -4.504e-01, 2.282e-01, -5.422e-02, 2.221e-03, 1.447e-03, -1.663e-04, -1.361e-05),
    10: (-3.044, -2.102e-01, 1.146e-01, -4.589e-02, 1.134e-02, -1.666e-03, 1.401e-04, -6.063e-06),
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
