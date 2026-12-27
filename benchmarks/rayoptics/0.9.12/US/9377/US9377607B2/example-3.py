"""US9377607B2/example-3: wide-angle lens, 13 elements, 10.31 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 10.31 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.1626, 1.7, (1.754999, 52.32)),  # 1
    (15.6654, 2.5001, None),
    (18.5185, 1.5, (1.7433, 49.33)),
    (9.1667, 10.0002, None),
    (-35.6209, 1.3, (1.592824, 68.63)),  # 5
    (72.1608, 0.1999, None),
    (32.9637, 3.8485, (1.882997, 40.76)),
    (-88.9919, 24.89, None),
    (0.0, 1.3, None),  # 9: stop
    (23.2681, 0.7098, (1.749505, 35.33)),  # 10
    (10.6134, 4.0002, (1.730766, 40.5)),
    (-217.4043, 3.71, None),
    (70.6398, 0.81, (1.816, 46.62)),
    (12.5439, 3.1009, (1.496999, 81.54)),
    (80.2554, 3.97, None),  # 15
    (18.3966, 5.2661, (1.497103, 81.56)),
    (-15.548, 1.2998, None),
    (-190.2596, 0.91, (1.816, 46.62)),
    (10.6329, 6.9998, (1.496999, 81.54)),
    (-43.2024, 0.5002, None),  # 20
    (-93.8146, 0.9998, (1.772499, 49.6)),
    (83.3309, 2.0, None),
    (207.1855, 3.4998, (1.6935, 53.2)),
    (-61.1919, 5.0, None),
    (0.0, 2.85, (1.516798, 64.2)),  # 25
    (0.0, 7.566, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, -1.5791748e-19, 7.4708761e-05, 2.2006315e-05, -4.3893283e-06, -4.5156322e-08, 4.0413793e-08, -1.5707268e-09, -9.2483596e-11, 7.1736074e-12, -1.2123136e-13),
    4: (-3.4466163, 7.4330164e-20, 5.6448129e-04, 9.9318182e-06, -6.0984273e-06, -3.3522638e-07, 6.9179199e-08, 1.4240991e-09, -3.6694221e-10, 1.5824701e-13, 5.9541787e-13),
    12: (0.0, -8.4703295e-20, 9.7782586e-06, 1.1312299e-05, -2.9080474e-06, 1.9711136e-07, 4.3336133e-08, -7.1671371e-09, -2.3771021e-11, 5.4765721e-11, -2.3651574e-12),
    16: (0.0, -2.9970387e-19, -6.6464608e-05, 3.4256164e-05, -7.309504e-06, 4.7354527e-07, 7.1823396e-08, -1.1026807e-08, 1.4041349e-11, 5.17134e-11, -1.3400706e-12),
    17: (0.0, 0.0, 3.9611343e-05, 1.6146359e-05, -2.1858179e-07, -5.8328847e-07, 5.549702e-08, 7.706491e-09, -1.0450619e-09, -3.0123786e-11, 5.5692013e-12),
    23: (0.0, -1.6940659e-19, -1.2510722e-04, 2.9409087e-05, -1.969522e-06, -5.7286704e-08, 1.6073819e-08, -4.5543815e-10, -3.2579672e-11, 1.4350072e-12, -3.4159547e-16),
    24: (0.0, -1.6940659e-19, -1.1538893e-04, 2.1777779e-05, -4.7755039e-07, -1.5001165e-07, 1.0807561e-08, 4.8558503e-10, -5.2467779e-11, -6.1693754e-13, 8.1904481e-14),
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
