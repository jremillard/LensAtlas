"""US9304297B2/example-7: miniature camera lens, 6 elements, 2.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.07 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.66385, 1.128, (1.53385, 53.84)),  # 1
    (-3.08243, 0.07, None),
    (0.0, 0.0, None),  # 3: stop
    (2.17891, 0.726, (1.53385, 53.84)),
    (-1.04317, 0.076, None),  # 5
    (-2.25751, 0.26, (1.63351, 23.63)),
    (4.87968, 0.505, None),
    (-0.80223, 0.535, (1.53385, 53.84)),
    (-0.62528, 0.07, None),
    (-1.75927, 0.264, (1.53385, 53.84)),  # 10
    (-2.19919, 0.07, None),
    (1.81595, 0.336, (1.53385, 53.84)),
    (1.2246, 0.453, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.257, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    4: (-25.801121, -5.2655915e-02, 5.5149625e-01, -1.2021846e+00, 1.3382454e+00, -2.8098986e-01, -2.5839185e+00, -1.4698232e+00, 5.423609e+00),
    5: (-0.34268442, 1.1305118e-01, -1.3117187e-01, 2.9035007e-01, -6.4593661e-01, -3.1451449e-01, 3.6274208e-01, -1.6447117e+00, 3.9906021e+00),
    6: (-7.1448107, 1.5388007e-01, -3.2751096e-01, 1.9184419e-01, -9.1626227e-01, -4.108179e-01, 1.3080511e+00, -1.1972722e-01, 1.6852203e+00),
    7: (-4.2078674, 8.0527562e-02, -2.620364e-01, 9.9932361e-01, -2.8585344e+00, 3.1024552e+00, -1.0467583e+00, -1.2452941e-01, 1.1307747e-01),
    8: (-0.78475364, -3.3063118e-01, 2.1279122e+00, -7.2750075e+00, 1.470955e+01, -1.4958234e+01, 5.5164253e+00, 2.4803473e+00, -2.1409074e+00),
    9: (-1.26209629, -2.8187366e-01, 1.4370175e+00, -4.1401092e+00, 5.7283397e+00, -3.4788534e+00, -3.1310092e-01, 1.4508491e+00, -4.4102535e-01),
    10: (-1.94677293, 8.1760697e-02, -8.2719312e-02, -4.9390818e-02, -1.9791584e-02, 1.2128124e-03, -6.843189e-03, -9.4726124e-03, -1.0456443e-02),
    11: (0.00000899999999993, -4.9142001e-02, 2.5366837e-02, -4.8303228e-03, -3.1513532e-03, -3.3822903e-04, 1.1293512e-03, 2.821545e-03, 2.6264856e-03),
    12: (-0.4747353, 7.8889632e-02, -1.0070889e+00, 1.1057872e+00, -4.0120315e-01, -1.4644685e-01, 1.8625621e-01, -6.160305e-02, 6.8838408e-03),
    13: (-8.7559478, 1.3080503e-01, -4.6104821e-01, 2.8627929e-01, 9.0022331e-02, -2.162738e-01, 1.1992016e-01, -3.0647959e-02, 3.3531823e-03),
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
