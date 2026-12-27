"""US8654242B2/example-15: miniature camera lens, 5 elements, 3.834 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.834 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.864, 0.54, (1.5447, 56.15)),
    (83.306, 0.05, None),
    (2.997, 0.3, (1.632, 23.41)),
    (1.481, 0.604, None),  # 5
    (12.22, 1.043, (1.5447, 56.15)),
    (-2.232, 0.286, None),
    (-1.841, 0.6, (1.583, 29.9)),
    (-0.988, 0.167, None),
    (-12.155, 0.5, (1.583, 29.9)),  # 10
    (1.087, 0.6, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.209, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.47074, 1.3827e-02, 2.7706e-02, 8.7401e-03, 4.1316e-03, 9.1486e-03, -1.3236e-02),
    3: (30.0, 5.4904e-02, 4.1399e-02, 3.1375e-02, 1.1703e-01, -2.1565e-01, 1.3145e-01),
    4: (-3.1078, -8.6803e-02, 5.0654e-02, 4.338e-03, 1.3106e-02, -3.0471e-02, 9.3149e-03),
    5: (-3.3921, -8.6012e-03, 2.1701e-02, -2.2325e-02, 3.9548e-02, -3.5315e-02, 1.3109e-02),
    6: (30.0, -8.804e-04, -1.075e-02, 1.0262e-02, -3.5264e-03, 5.5161e-04, 8.1402e-06),
    7: (-0.24882, 5.8941e-03, -9.1961e-03, 3.1482e-03, 1.946e-03, -1.0809e-03, 2.3742e-04),
    8: (-0.093573, 8.4262e-03, 2.4177e-02, 3.2111e-03, -2.3055e-03, -3.4532e-05, 1.0951e-04),
    9: (-3.8208, -8.3132e-02, 5.2797e-02, -9.4049e-03, 1.2828e-03, -3.3834e-04, 4.295e-05),
    10: (16.256, -7.6116e-02, 1.4095e-02, 1.0847e-03, -8.163e-04, 2.3551e-04, -2.8127e-05),
    11: (-6.5072, -5.4925e-02, 1.6671e-02, -4.2152e-03, 6.3281e-04, -4.4359e-05, 8.6658e-07),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
