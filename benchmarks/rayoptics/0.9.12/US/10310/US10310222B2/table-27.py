"""US10310222B2/table-27: miniature camera lens, 6 elements, 4 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2831, None),  # 1
    (0.0, -0.2831, None),  # 2: stop
    (2.2591, 0.5465, (1.545, 56)),
    (6.7599, 0.2615, None),
    (2.8241, 0.254, (1.661, 20.4)),  # 5
    (1.7008, 0.2174, None),
    (3.4615, 0.6832, (1.545, 56)),
    (-16.3098, 0.44, None),
    (-4.15, 0.4, (1.545, 56)),
    (19.9596, 0.1, None),  # 10
    (1.657, 0.4859, (1.545, 56)),
    (7.9636, 0.42, None),
    (1.5764, 0.45, (1.545, 56)),
    (0.9813, 0.3315, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.6, None),
    (0.0, -0.001452, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 6.33685e-03, -1.70898e-02, 4.29366e-02, -5.22087e-02, 3.25072e-02, -8.15026e-03, 0.0, 0.0, 0.0),
    4: (0.0, -3.26081e-02, 1.44101e-02, 3.29615e-02, -6.27815e-02, 4.20435e-02, -1.13165e-02, 0.0, 0.0, 0.0),
    5: (0.0, -2.24435e-01, 1.41673e-01, -3.30434e-02, -7.48612e-03, -2.71107e-02, 3.17555e-02, -9.94516e-03, 0.0, 0.0),
    6: (0.0, -2.46041e-01, 1.27268e-01, 1.25015e-02, -9.40879e-02, 7.08112e-02, -2.4398e-02, 3.33824e-03, 0.0, 0.0),
    7: (0.0, -2.48488e-02, -2.53024e-02, -9.19257e-03, 4.5514e-02, -4.9142e-02, 2.09901e-02, -3.09498e-03, 0.0, 0.0),
    8: (0.0, -5.56212e-03, 1.47432e-02, -6.8705e-02, 6.63355e-02, -3.82396e-02, 1.14207e-02, -1.34155e-03, 0.0, 0.0),
    9: (0.0, -9.56909e-02, 2.09734e-01, -3.17043e-01, 2.81432e-01, -1.49588e-01, 4.84136e-02, -8.75272e-03, 6.47538e-04, 0.0),
    10: (0.0, -3.38929e-01, 2.57576e-01, -1.55825e-01, 6.79933e-02, -1.8315e-02, 5.36156e-03, -1.7375e-03, 2.43343e-04, 0.0),
    11: (-1.0, -3.16836e-02, -4.54441e-02, 4.87886e-02, -8.42348e-02, 7.24781e-02, -3.16231e-02, 7.23469e-03, -8.20878e-04, 3.61682e-05),
    12: (0.0, 2.42384e-01, -1.42736e-01, -5.76241e-02, 1.02321e-01, -5.60202e-02, 1.68682e-02, -2.9802e-03, 2.89838e-04, -1.19745e-05),
    13: (-1.0, -3.36221e-01, 1.00269e-01, 5.05812e-02, -7.15132e-02, 3.56805e-02, -9.64108e-03, 1.47848e-03, -1.20721e-04, 4.06915e-06),
    14: (-1.0, -4.49994e-01, 2.9939e-01, -1.59025e-01, 6.09757e-02, -1.62042e-02, 2.88416e-03, -3.25516e-04, 2.0933e-05, -5.81931e-07),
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
