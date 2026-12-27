"""US8508648B2/example-6: miniature camera lens, 4 elements, 3.624 mm, f/2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.624 / 2.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.088, 0.77, (1.5247, 56.2)),
    (24.735, 0.115, None),
    (7.492, 0.28, (1.6142, 26)),
    (3.35, 0.65, None),  # 5
    (-1.195, 0.36, (1.5434, 56)),
    (-1.031, 0.25, None),
    (1.124, 0.56, (1.5247, 56.2)),
    (0.942, 0.5, None),
    (0.0, 0.3, (1.51633, 64.1)),  # 10
    (0.0, 1.0217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.5268068, 1.962662e-02, -1.203564e-01, 2.038267e-01, -1.63468e-01, 0.0, 0.0, 0.0),
    3: (0.0, -7.715397e-02, -4.575447e-01, 5.105667e-01, -2.44658e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.298323e-01, -8.194405e-01, 8.256134e-01, -2.583833e-01, 0.0, 0.0, 0.0),
    5: (7.347353, -5.543249e-03, -5.892791e-01, 8.334172e-01, -6.20692e-01, 1.716501e-01, 0.0, 0.0),
    6: (-1.831302, 9.883826e-02, -9.617348e-02, -9.233483e-03, 4.983944e-02, 1.43388e-01, -2.41332e-01, 9.355704e-02),
    7: (-0.4775867, -2.335358e-01, 8.144476e-01, -1.12471e+00, 8.024938e-01, -1.16454e-01, -9.578033e-02, 3.04256e-02),
    8: (-10.07348, -1.283652e-01, 9.197427e-02, -5.632697e-02, 2.170959e-02, -4.677104e-03, 4.145128e-04, 0.0),
    9: (-5.418946, -1.303724e-01, 7.997797e-02, -4.336188e-02, 1.546675e-02, -3.526559e-03, 4.627133e-04, -2.743192e-05),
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
