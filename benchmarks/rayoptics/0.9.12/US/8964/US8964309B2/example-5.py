"""US8964309B2/example-5: miniature camera lens, 5 elements, 3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.12, None),  # 1: stop
    (1.585, 0.41, (1.53463, 56.22)),
    (-10.824, 0.06, None),
    (-13.034, 0.27, (1.61417, 25.64)),
    (2.555, 0.15, None),  # 5
    (2.867, 0.33, (1.53463, 56.22)),
    (12.458, 0.55, None),
    (-4.876, 0.45, (1.53463, 56.22)),
    (-0.86, 0.32, None),
    (-3.612, 0.32, (1.53463, 56.22)),  # 10
    (1.011, 0.5, None),
    (0.0, 0.26, (1.51633, 64.14)),
    (0.0, 0.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.073, 8.76209e-03, -7.25425e-02, 6.10672e-02, -2.51086e-01, 0.0, 0.0),
    3: (-1000.001, -1.12976e-01, 2.79879e-01, -7.13697e-01, 3.77493e-01, 0.0, 0.0),
    4: (-130.429, -2.31373e-02, 4.04022e-01, -9.44659e-01, 7.63108e-01, 0.0, 0.0),
    5: (-34.882, 1.49784e-01, 2.11604e-02, -7.41582e-02, -6.40844e-02, 1.04104e-01, 0.0),
    6: (-52.517, 7.38904e-03, -1.57116e-01, 2.43176e-01, -8.85103e-02, 0.0, 0.0),
    7: (-233.333, -9.77744e-02, 3.08571e-02, -1.36299e-01, 1.68079e-01, 0.0, 0.0),
    8: (0.046, -4.32704e-02, 2.68741e-02, 3.89143e-03, -4.89829e-02, 2.03943e-02, 0.0),
    9: (-3.342, -6.43478e-02, 5.24999e-02, 3.5571e-02, -3.00506e-02, 4.50924e-03, 0.0),
    10: (-23.956, -7.41601e-02, 2.80861e-02, -1.41471e-03, -6.2079e-04, 5.87399e-06, 8.77005e-06),
    11: (-7.942, -6.68442e-02, 2.74957e-02, -7.35357e-03, 9.59897e-04, -4.95328e-05, -6.25941e-07),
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
