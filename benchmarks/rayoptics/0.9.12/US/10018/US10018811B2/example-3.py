"""US10018811B2/example-3: camera lens, 14 elements, 16.49 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 16.49 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.706, 1.8, (1.92119, 23.96)),  # 1
    (18.2532, 5.0246, None),
    (57.8162, 1.8, (1.58313, 59.46)),
    (23.5856, 9.6817, None),
    (-38.8477, 1.4, (1.48749, 70.24)),  # 5
    (43.9721, 0.9985, None),
    (67.8014, 5.1548, (2.001, 29.13)),
    (-58.5261, 1.41, (1.51742, 52.43)),
    (-153.8933, 0.13, None),
    (29.2976, 4.5967, (1.883, 40.76)),  # 10
    (222.3909, 5.84, None),
    (23.5355, 4.0344, (1.816, 46.62)),
    (149.2031, 0.236, None),
    (38.579, 1.1, (1.95906, 17.47)),
    (16.4746, 4.0674, None),  # 15
    (0.0, 3.3737, None),  # 16: stop
    (-13.9726, 1.7576, (1.80348, 40.45)),
    (-14.9863, 2.2429, None),
    (-25.1188, 3.7585, (1.59282, 68.62)),
    (-11.3526, 1.4, (1.74077, 27.79)),  # 20
    (-16.9261, 0.13, None),
    (1099.872, 6.5721, (1.497, 81.61)),
    (-17.3475, 1.0, None),
    (108.436, 2.0807, (2.001, 29.13)),
    (-388.4758, 2.2204, None),  # 25
    (-166.417, 1.3, (1.89286, 20.36)),
    (66.6777, 9.0, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 3.0594, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.79779601, -6.9846558e-04, 3.403618e-04, -1.3392073e-05, -5.8868271e-06, 1.2130161e-06, -9.3936076e-08, 1.2480526e-09, 1.0396989e-10, 1.4353139e-11, -1.0046307e-12, -6.0946865e-14, 1.8634284e-15, 2.584225e-16, 7.9035821e-18, -1.3972849e-18, -2.0929379e-20, 4.2639808e-21, -9.1345334e-23),
    4: (-0.10849889, -8.1859783e-04, 4.4005324e-04, -4.8704908e-05, 1.3018176e-06, 3.0851783e-07, -2.615712e-08, 2.4283132e-10, -3.6785191e-10, 5.0871939e-11, 1.6908288e-12, -3.968818e-13, -1.3058809e-14, 2.8316972e-15, -2.9702522e-17, -3.2494268e-18, -3.1467823e-19, 2.9515492e-20, -5.9737889e-22),
    17: (0.3581104, 4.389467e-04, -5.7402915e-04, 3.6494293e-04, -8.2832464e-05, -3.0924457e-06, 4.8360213e-06, -5.7443079e-07, 8.0609399e-09, -2.70615e-08, 9.4869944e-09, -8.7093274e-10, -7.3028269e-11, 2.4855664e-11, -2.8611845e-12, 1.4608615e-13, 7.7704286e-15, -1.5322749e-15, 6.0389158e-17),
    18: (-0.36573085, 3.6347751e-04, -3.0935766e-04, 1.8342083e-04, -2.4359825e-05, -5.333599e-06, 1.4890562e-06, 1.7669336e-07, -5.2670895e-08, -4.6955782e-09, 7.624444e-10, 2.0133476e-10, -9.7343986e-12, -4.7419106e-12, 1.100241e-13, 6.4152069e-14, -6.9568059e-16, -6.3822337e-16, 3.2414456e-17),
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
