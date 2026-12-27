"""US12831098B2/table-9: miniature camera lens, 5 elements, 3.75 mm, f/2.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.75 / 2.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.058, None),  # 1: stop
    (2.813, 0.987, (1.5444, 55.82)),
    (-1.918, 0.032, None),
    (-8.351, 0.331, (1.67, 19.39)),
    (3.951, 0.2, None),  # 5
    (102.12, 0.435, (1.5444, 55.82)),
    (-77.987, 0.309, None),
    (-1.17, 0.443, (1.5444, 55.82)),
    (-1.768, 0.075, None),
    (1.159, 0.833, (1.5346, 55.69)),  # 10
    (1.178, 0.845, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.487, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-7.6879, 1.6251e-02, 1.8597e-01, -3.3837e+00, 2.8526e+01, -1.4957e+02, 4.8822e+02, -9.5494e+02, 1.0177e+03, -4.528e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-12.383, 9.4184e-01, -9.3696e+00, 5.485e+01, -2.4374e+02, 7.978e+02, -1.8316e+03, 2.7616e+03, -2.4439e+03, 9.6084e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (8.1874, 1.1972e+00, -1.0786e+01, 6.9231e+01, -3.5774e+02, 1.4104e+03, -4.047e+03, 8.0255e+03, -1.028e+04, 7.5809e+03, -2.4273e+03, 0.0, 0.0, 0.0, 0.0),
    5: (-81.459, 4.3129e-01, -3.0614e+00, 1.4963e+01, -6.0787e+01, 1.8511e+02, -3.9504e+02, 5.4549e+02, -4.2544e+02, 1.4086e+02, -2.8399e-01, 0.0, 0.0, 0.0, 0.0),
    6: (14373.0, 1.1543e-01, -3.1074e+00, 2.6683e+01, -2.3816e+02, 1.7242e+03, -9.1718e+03, 3.5053e+04, -9.5995e+04, 1.8779e+05, -2.5942e+05, 2.4665e+05, -1.5342e+05, 5.6202e+04, -9.2021e+03),
    7: (6835.9, 4.1351e-01, -4.0997e+00, 2.8615e+01, -1.9009e+02, 9.678e+02, -3.5761e+03, 9.5605e+03, -1.8608e+04, 2.64e+04, -2.7032e+04, 1.9467e+04, -9.3592e+03, 2.6981e+03, -3.5269e+02),
    8: (-1.2878, 1.1915e+00, -6.4092e+00, 3.7789e+01, -1.9734e+02, 7.6541e+02, -2.1285e+03, 4.2443e+03, -6.0843e+03, 6.2056e+03, -4.3348e+03, 1.8824e+03, -3.7238e+02, -3.4876e+01, 2.2103e+01),
    9: (-0.10139, -1.3991e+00, 1.3204e+01, -9.0949e+01, 4.4951e+02, -1.596e+03, 4.1011e+03, -7.6737e+03, 1.0483e+04, -1.0421e+04, 7.4441e+03, -3.7188e+03, 1.2325e+03, -2.4335e+02, 2.165e+01),
    10: (-37.683, 9.3749e-02, -2.4268e+00, 9.5219e+00, -2.5161e+01, 4.807e+01, -6.7039e+01, 6.8305e+01, -5.0823e+01, 2.7472e+01, -1.0646e+01, 2.879e+00, -5.1429e-01, 5.4611e-02, -3.132e-03),
    11: (-7.8981, -4.7975e-02, -2.1431e-01, 5.4032e-01, -7.6496e-01, 7.3763e-01, -5.0758e-01, 2.5339e-01, -9.2282e-02, 2.445e-02, -4.6534e-03, 6.1902e-04, -5.4586e-05, 2.865e-06, -6.775e-08),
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
