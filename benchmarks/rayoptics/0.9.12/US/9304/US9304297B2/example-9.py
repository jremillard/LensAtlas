"""US9304297B2/example-9: miniature camera lens, 6 elements, 2.06 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.06 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.46765, 0.835, (1.53013, 63.84)),  # 1
    (-3.06059, 0.07, None),
    (0.0, 0.0, None),  # 3: stop
    (2.47327, 0.638, (1.53385, 53.84)),
    (-1.01341, 0.07, None),  # 5
    (-2.01945, 0.26, (1.60912, 26.08)),
    (16.61093, 0.447, None),
    (-0.95856, 0.641, (1.53101, 63.81)),
    (-0.56931, 0.07, None),
    (-1.1437, 0.26, (1.62536, 28.35)),  # 10
    (-1.86431, 0.07, None),
    (1.98435, 0.306, (1.53385, 53.84)),
    (1.14536, 0.453, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.297, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    4: (-27.929861, -4.9392867e-02, 4.8066832e-01, -1.1980466e+00, 1.2486178e+00, -5.2976998e-01, -1.9452913e+00, 2.4186368e+00, -2.8019615e+00),
    5: (-0.03792725, 1.334409e-01, -1.2145719e-01, 2.7668988e-01, -5.7409266e-01, -2.2806529e-01, 1.8341882e-01, -1.5906488e+00, 4.0249647e+00),
    6: (-5.9546371, 2.1673862e-01, -4.1089401e-01, 1.9941712e-01, -9.2723871e-01, -3.8418479e-01, 1.4429689e+00, 4.5048826e-01, 7.7220193e-01),
    7: (-5.7961301, 1.1567583e-01, -2.8653673e-01, 9.7550434e-01, -2.8642991e+00, 3.118966e+00, -1.0189239e+00, -1.208371e-01, 1.0980418e-01),
    8: (-1.13909266, -3.6219756e-01, 2.0750788e+00, -7.2648847e+00, 1.4741244e+01, -1.4940518e+01, 5.4082814e+00, 2.3666169e+00, -1.865962e+00),
    9: (-1.074331926, -1.2627124e-01, 1.4278331e+00, -4.1399423e+00, 5.729374e+00, -3.4829536e+00, -3.2579016e-01, 1.4485185e+00, -4.0441052e-01),
    10: (-0.58066774, 2.5130933e-01, -1.2876215e-01, -4.5260362e-02, -2.2962672e-02, -6.7424438e-03, 5.479596e-03, -2.9754595e-03, -1.773765e-02),
    11: (-0.00000646000000004, 3.1654786e-02, -2.8487488e-03, -3.3787899e-03, -2.9957855e-03, 5.7408087e-04, 8.222133e-04, 1.3888636e-03, 3.1758432e-03),
    12: (-0.32925821, 1.0419846e-01, -1.0091406e+00, 1.1034758e+00, -4.0216605e-01, -1.4597421e-01, 1.8610589e-01, -6.1603809e-02, 6.8873513e-03),
    13: (-7.4283295, 1.4493218e-01, -4.6897451e-01, 2.888298e-01, 9.0084799e-02, -2.1671379e-01, 1.1977073e-01, -3.0667761e-02, 3.3514639e-03),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
