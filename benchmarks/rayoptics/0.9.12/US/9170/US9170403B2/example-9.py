"""US9170403B2/example-9: miniature camera lens, 5 elements, 3.19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.19 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.47289, 0.387, (1.53391, 55.89)),  # 1
    (2.66051, 0.06, None),
    (0.0, 0.189, None),  # 3: stop
    (6.35692, 0.339, (1.63351, 23.63)),
    (2.91879, 0.121, None),  # 5
    (3.63074, 0.54, (1.53391, 55.89)),
    (-7.89233, 0.262, None),
    (2.06359, 0.304, (1.54488, 54.87)),
    (4.66118, 0.568, None),
    (2.94594, 0.458, (1.53391, 55.89)),  # 10
    (1.08638, 0.581, None),
    (0.0, 0.092, (1.51633, 64.14)),
    (0.0, 0.116, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (0.88802, 2.87287e-02, -1.44789e-01, -3.7821e-01, 2.86069e+00, -7.02226e+00, 7.83791e+00, -3.71202e+00, 2.89385e-01),
    2: (6.59595, 2.81425e-03, -1.05765e-01, -1.81132e-01, 3.42041e-01, -4.81392e-01, 2.9423e-01, -2.21937e-01, -3.31229e-02),
    4: (4.0, 6.4782e-02, -1.06524e+00, 4.69633e+00, -1.4986e+01, 2.77662e+01, -2.92119e+01, 1.54888e+01, -2.92267e+00),
    5: (-18.8043, 1.37174e-01, -1.3279e+00, 5.02802e+00, -1.23109e+01, 1.87154e+01, -1.74889e+01, 9.39371e+00, -2.19979e+00),
    6: (-8.93125, -3.90978e-02, 1.66571e-01, -1.4509e+00, 4.82216e+00, -8.46906e+00, 8.09308e+00, -3.86008e+00, 6.94611e-01),
    7: (40.8777, -1.20746e-01, 6.04293e-01, -3.4691e+00, 8.39432e+00, -1.14784e+01, 9.19811e+00, -4.04141e+00, 7.70494e-01),
    8: (0.51484, 2.87768e-02, -4.34143e-01, 6.3113e-01, -1.01571e+00, 1.24149e+00, -1.26718e+00, 7.41117e-01, -1.72176e-01),
    9: (-8.18541, -6.21545e-03, -1.76532e-02, -1.50386e-01, 9.19259e-01, -1.91408e+00, 1.7133e+00, -6.92618e-01, 1.04021e-01),
    10: (-4.95064, 6.90835e-02, -7.8085e-01, 5.58526e-01, -3.97998e-03, -1.35326e-01, 8.46161e-02, -3.11372e-02, 4.99242e-03),
    11: (-5.28187, 1.07934e-01, -5.27088e-01, 5.1397e-01, -1.93343e-01, -8.5345e-03, 3.13255e-02, -9.7916e-03, 1.03286e-03),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
