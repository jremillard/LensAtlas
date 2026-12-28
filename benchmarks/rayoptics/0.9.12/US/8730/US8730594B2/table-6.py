"""US8730594B2/table-6: miniature camera lens, 4 elements, 3.24 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.24 / 2.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.6995, 0.723, (1.5346, 56.2)),  # 1: stop
    (-5.8708, 0.116, None),
    (-4.4436, 0.379, (1.6142, 25.6)),
    (8.2306, 0.45, None),
    (-2.1959, 0.559, (1.5441, 56)),  # 5
    (-0.6198, 0.03, None),
    (-100.0, 0.483, (1.5346, 56.2)),
    (0.7354, 0.7, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.413256582, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.791, 2.221e-02, -1.026e-01, 1.933e-01, -4.347e-01, 0.0, 0.0, 0.0),
    2: (0.0, -2.926e-01, -1.544e-01, 3.067e-01, -2.089e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.325e-01, -1.554e-01, 5.505e-01, -1.37e-01, 0.0, 0.0, 0.0),
    4: (-29.55, -6.048e-02, -9.395e-04, 9.007e-02, -1.423e-01, 8.051e-02, 0.0, 0.0),
    5: (0.71, 6.936e-02, -4.231e-01, 2.236e+00, -6.091e+00, 8.765e+00, -6.571e+00, 1.974e+00),
    6: (-3.837, -3.15e-01, 5.549e-01, -5.49e-01, 3.037e-01, -6.809e-03, -6.093e-02, 2.144e-02),
    7: (0.0, -7.214e-02, 3.64e-03, 5.307e-03, 0.0, 0.0, 0.0, 0.0),
    8: (-7.114, -1.468e-01, 1.121e-01, -7.492e-02, 3.249e-02, -8.854e-03, 1.352e-03, -8.878e-05),
    10: (0.3067, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
