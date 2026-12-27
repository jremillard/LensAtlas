"""US11906715B2/example-3: camera lens, 13 elements, 30.913 mm, f/3.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 30.913 / 3.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (147.31292, 2.0, (1.81, 41)),  # 1
    (17.38594, 7.97, None),
    (-61.02975, 1.05, (1.497, 81.59)),
    (55.99901, 2.444, None),
    (-175.23762, 2.994, (1.71736, 29.51)),  # 5
    (-64.67485, 7.677, None),
    (47.96286, 5.233, (1.72, 43.69)),
    (-71.42953, 6.126, None),
    (24.00874, 1.0, (1.80166, 44.28)),
    (14.00153, 6.713, (1.60042, 61.94)),  # 10
    (156.45803, 6.513, None),
    (0.0, 4.988, None),  # 12: stop
    (48.14207, 1.5, (1.91082, 35.25)),
    (10.5912, 5.79, (1.56907, 71.31)),
    (346.00707, 4.853, None),  # 15
    (-84.02309, 5.0, (1.58913, 61.15)),
    (-18.00757, 1.232, None),
    (-356.46683, 5.407, (2.00272, 19.32)),
    (-30.01424, 1.026, (1.738, 32.33)),
    (48.39223, 3.672, None),  # 20
    (-48.10262, 0.9, (1.98613, 16.48)),
    (-122.10592, 3.02, None),
    (137.7953, 3.842, (1.63545, 59.73)),
    (-115.98254, 24.391, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 0.023, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    1: (0.0, 1.7190323e-06, -7.4474335e-07, 3.0051321e-08, 8.1417469e-12, 2.641944e-11, -8.4613032e-13, -6.7674963e-14, -5.2825214e-15, 1.3685955e-17, -2.181723e-17, 1.9880799e-18, 7.8661839e-20, 9.0261546e-21, -5.4358767e-22, -4.4806487e-23, 2.0403062e-24, -5.5439226e-27),
    2: (0.0, -1.0324755e-05, -9.9518618e-07, -6.4950083e-09, 1.0528595e-09, -1.9802457e-10, 9.3801528e-12, -2.6840622e-14, -9.6141003e-14, 9.2320265e-15, -9.7218804e-16, 3.3672325e-17, 4.2370872e-18, -9.1536371e-19, 7.0329374e-20, -3.5736344e-22, -1.5453784e-22, 3.7714093e-24),
    16: (0.0, -3.6874743e-05, 1.5262016e-06, 2.2784479e-07, -9.82093e-08, 4.286643e-10, 1.4337539e-09, 4.1053517e-11, -1.4808362e-11, -7.4799199e-13, 9.9226988e-14, 2.1856025e-15, 2.2178857e-16, -2.2420853e-16, 3.2929455e-17, 2.2161945e-19, -2.7567893e-19, 1.1764954e-20),
    17: (0.0, -1.7507432e-05, 1.8963888e-06, -1.6630172e-07, -4.0718008e-08, 3.0729611e-09, 2.2019263e-10, -1.0135846e-11, -1.3635971e-12, 3.6925212e-14, -2.684712e-14, 1.3212027e-15, 1.8274698e-16, 3.5944816e-17, -3.1433068e-18, -6.075351e-19, 6.085481e-20, -9.4474266e-22),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
