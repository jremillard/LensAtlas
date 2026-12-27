"""US8976466B2/example-2: miniature camera lens, 5 elements, 5.13 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.13 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.21, None),  # 1: stop
    (2.466, 0.82, (1.53463, 56.22)),
    (-17.844, 0.13, None),
    (7.183, 0.3, (1.61417, 25.64)),
    (2.175, 0.46, None),  # 5
    (5.332, 0.63, (1.53463, 56.22)),
    (28.938, 0.81, None),
    (-2.856, 0.64, (1.53463, 56.22)),
    (-1.315, 0.26, None),
    (9.157, 0.87, (1.53463, 56.22)),  # 10
    (1.575, 0.86, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.865, 4.9847e-03, 1.70004e-03, -2.3355e-05, -6.65461e-04, 0.0, 0.0),
    3: (-74.21, -6.69903e-03, 2.93033e-02, -2.36324e-02, 4.79004e-03, 0.0, 0.0),
    4: (-121.991, -3.91275e-02, 6.97216e-02, -4.85969e-02, 1.08383e-02, 0.0, 0.0),
    5: (-8.352, 1.42166e-03, 4.17708e-02, -2.61007e-02, 5.50884e-03, 0.0, 0.0),
    6: (-45.007, 1.22715e-02, -1.95254e-02, 9.76919e-03, -1.50533e-03, 0.0, 0.0),
    7: (-620.583, -4.84435e-03, -2.75959e-03, -2.93339e-03, 7.95875e-04, 0.0, 0.0),
    8: (0.084, -7.53214e-03, 8.40059e-03, -1.709e-03, -2.7391e-04, -4.70115e-05, 0.0),
    9: (-1.888, -7.41935e-03, -3.19839e-03, 3.2657e-03, -4.51553e-04, -7.44909e-06, 0.0),
    10: (-367.084, -1.66804e-02, 1.59274e-03, 4.94652e-05, -1.48995e-05, -1.28361e-07, 2.97799e-08),
    11: (-6.595, -1.86693e-02, 2.62509e-03, -2.9914e-04, 1.64284e-05, -3.17449e-07, -7.92194e-09),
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
