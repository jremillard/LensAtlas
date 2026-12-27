"""US8614856B2/embodiment-2: miniature camera lens, 4 elements, 4.715 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.715 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.751, 0.638, (1.5247, 56.2)),  # 1: stop
    (-4.343, 0.028, None),
    (-69.176, 0.348, (1.585, 30)),
    (2.296, 0.946, None),
    (-1.489, 0.623, (1.5247, 56.2)),  # 5
    (-0.809, 0.054, None),
    (-111.906, 0.539, (1.5247, 56.2)),
    (1.424, 0.8, None),
    (0.0, 0.25, (1.5168, 64.2)),
    (0.0, 1.098, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0007672, -2.658e-02, -2.132e-02, -5.304e-02, 4.325e-02, -6.171e-02, 0.0, 0.0),
    2: (0.113, 2.264e-02, -7.042e-02, -8.543e-02, 1.2558e-01, -6.711e-02, 0.0, 0.0),
    3: (78.473, 5.51e-02, -9.749e-03, -6.911e-02, 1.1494e-01, -3.661e-02, 0.0, 0.0),
    4: (0.082, 3.84e-02, 4.7e-02, -5.85e-03, -7.282e-03, 1.207e-02, 0.0, 0.0),
    5: (0.071, -1.965e-04, -8.065e-02, 1.536e-01, -8.792e-03, -1.893e-02, 0.0, 0.0),
    6: (-3.376, -2.102e-01, 1.3252e-01, -7.306e-02, 5.169e-02, -8.685e-04, -5.104e-03, 0.0),
    7: (462.062, -6.881e-02, -8.981e-03, 4.674e-02, -3.489e-02, 1.055e-02, -1.13e-03, 0.0),
    8: (-13.394, -1.0986e-01, 5.672e-02, -2.901e-02, 1.082e-02, -2.898e-03, 4.636e-04, -3.347e-05),
    10: (0.0551, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
