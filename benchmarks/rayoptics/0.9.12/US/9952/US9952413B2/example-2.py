"""US9952413B2/example-2: wide-angle lens, 7 elements, 2.43 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.43 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.1022, 1.5, (1.61997, 63.88)),  # 1
    (7.4563, 2.1735, None),
    (5.5404, 1.0463, (1.61921, 63.85)),
    (1.7907, 2.5, None),
    (7.7347, 2.0, (1.9165, 31.6)),  # 5
    (-189.9696, 2.0, None),
    (0.0, 0.2, None),  # 7: stop
    (-6.5868, 1.2519, (1.92286, 20.88)),
    (-12.3956, 0.2, None),
    (10.1612, 2.0954, (1.61997, 63.88)),  # 10
    (-4.4145, 0.2, None),
    (11.8191, 2.5, (1.61881, 63.85)),
    (-3.7573, 0.2, None),
    (-4.0515, 1.0024, (2.00178, 19.32)),
    (-9.1811, 3.0005, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-5.6145543, -7.4634167e-04, -2.4869841e-04, -1.7706157e-05, 4.2582511e-06, 1.0665174e-06, -9.4050709e-09, -2.4720832e-08, 1.1276763e-09),
    4: (-1.037175925, -1.3125381e-03, -2.8345217e-05, -1.0895763e-05, -8.4760057e-06, -1.9236327e-06, -8.8849883e-08, -2.579601e-08, -3.8820092e-09),
    8: (9.000001, 1.5608788e-04, -3.5650904e-05, -8.713267e-05, 1.9605122e-04, 6.8776306e-05, -4.3107223e-05, 3.3119614e-05, 1.1038578e-04),
    9: (6.750176, 3.3712198e-05, 2.0487424e-04, 1.3698982e-04, 7.1793553e-05, 1.9956746e-05, 2.9429085e-05, 1.0864481e-05, 4.5356657e-06),
    12: (-10.9899059, -6.8336793e-05, -8.8698181e-05, 1.4974775e-05, 1.0128634e-05, 2.7992643e-06, 7.5929525e-07, 1.7353081e-07, 7.1880955e-08),
    13: (-1.89147878, 1.0286327e-04, 5.2001098e-04, 1.3298815e-04, -1.5212331e-05, -7.9922531e-06, -1.2429596e-07, 1.7958759e-07, 1.0715447e-08),
    14: (-0.49754623, 1.6129016e-03, 1.5710523e-04, 5.9409212e-05, 1.3701715e-05, 3.9505773e-06, -5.3906044e-07, -1.5425452e-07, -8.8536471e-08),
    15: (4.0260469, 2.0290316e-03, 6.6763621e-04, 8.9227159e-05, -6.2309009e-06, -7.9813698e-06, 4.472129e-06, 1.0356941e-06, 7.4431124e-08),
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
print(json.dumps(out))
