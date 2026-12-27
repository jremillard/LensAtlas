"""US8704936B2/example-3: miniature camera lens, 4 elements, 4.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.01 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (1.618, 0.57, (1.53463, 56.22)),
    (-7.207, 0.05, None),
    (228.031, 0.31, (1.61417, 25.64)),
    (2.396, 0.63, None),  # 5
    (-2.572, 0.59, (1.53463, 56.22)),
    (-1.212, 0.4, None),
    (17.891, 0.75, (1.53463, 56.22)),
    (1.636, 0.4, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11, -1.48295e-02, 9.40672e-02, -2.81596e-01, 3.31236e-01, -1.34793e-01, 2.40126e-02, -5.21207e-02),
    3: (-115.631, 2.36954e-01, -5.81551e-01, 3.83617e-01, 4.5329e-01, -3.31586e-01, -1.49716e-01, -1.86925e-01),
    4: (0.0, 3.12217e-01, -6.36115e-01, 1.41947e-01, 9.67935e-01, 6.57894e-02, -1.84299e+00, 1.01946e+00),
    5: (-0.484, 1.27892e-01, -1.06713e-01, -2.15294e-01, 5.05482e-01, 2.37596e-01, -8.02847e-01, 3.55007e-01),
    6: (-9.209, -3.98414e-02, 1.61549e-02, -5.18492e-02, 4.69838e-02, -9.79313e-03, 0.0, 0.0),
    7: (-4.082, -1.397e-01, 1.33882e-01, -1.34023e-01, 8.09145e-02, -1.59378e-02, 0.0, 0.0),
    8: (-1000.0, -6.25693e-02, -3.65916e-03, 1.07249e-02, -2.91644e-03, 3.33416e-04, -1.43173e-05, 0.0),
    9: (-7.016, -5.82346e-02, 1.55767e-02, -3.5704e-03, 4.73891e-04, -3.41308e-05, 1.161e-06, 0.0),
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
