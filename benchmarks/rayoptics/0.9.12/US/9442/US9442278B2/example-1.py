"""US9442278B2/example-1: wide-angle lens, 14 elements, 10.33 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 10.33 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.9076, 1.7, (1.754999, 52.32)),  # 1
    (17.1234, 4.0, None),
    (35.6783, 1.5, (1.74025, 49.12)),
    (11.9671, 8.68, None),
    (-39.7818, 1.3, (1.592824, 68.63)),  # 5
    (44.8286, 0.1, None),
    (32.2764, 4.67, (1.882997, 40.76)),
    (-67.7357, 25.91, None),
    (0.0, 1.3, None),  # 9: stop
    (22.3243, 3.0, (1.581029, 59.23)),  # 10
    (-3623.6878, 1.3, None),
    (577.6778, 0.71, (1.816, 46.62)),
    (16.619, 3.8, (1.733937, 51.47)),
    (-41.8885, 3.75, None),
    (-27.941, 0.71, (1.772499, 49.6)),  # 15
    (26.182, 3.06, (1.496999, 81.54)),
    (-39.844, 1.97, None),
    (18.4297, 5.0, (1.497103, 81.56)),
    (-17.5629, 1.3, None),
    (220.7677, 0.91, (1.804, 46.58)),  # 20
    (10.652, 6.3, (1.496999, 81.54)),
    (-83.55, 1.0, (1.696797, 55.53)),
    (49.9738, 2.0, None),
    (416.7292, 4.0, (1.6935, 53.18)),
    (-48.3381, 5.0, None),  # 25
    (0.0, 2.85, (1.516798, 64.2)),
    (0.0, 7.6391, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 0.0, 2.584318e-04, -7.8805637e-06, -3.5980953e-06, 1.6095961e-07, 2.2978051e-08, -1.5416422e-09, -4.0438312e-11, 5.0566122e-12, -9.9545849e-14),
    4: (-4.298432, -4.4558881e-06, 5.5484444e-04, -1.2840395e-05, -4.0404631e-06, -2.0257653e-07, 4.3385992e-08, 2.035652e-09, -2.8487869e-10, -3.3536803e-12, 5.65287e-13),
    10: (0.0, 0.0, 1.9450862e-06, -2.6510883e-05, 9.2762597e-06, -1.0108176e-06, -1.3268194e-07, 3.3304332e-08, -6.2858817e-10, -2.6696016e-10, 1.4450909e-11),
    11: (0.0, 0.0, 4.3055171e-05, -4.7563942e-05, 1.5741695e-05, -1.3970041e-06, -3.3239681e-07, 6.9972366e-08, -5.4620266e-10, -7.1336476e-10, 4.1858983e-11),
    18: (0.0, 0.0, 1.3578295e-05, -9.1406993e-06, 5.1811411e-07, 3.2116393e-07, -3.7667873e-08, -3.113606e-09, 5.4785448e-10, 8.4337876e-12, -2.38651e-12),
    19: (0.0, 0.0, 8.328714e-05, 9.4589682e-06, -3.5236718e-06, 5.8093125e-07, -1.2202069e-09, -9.8162042e-09, 6.926661e-10, 4.324088e-11, -4.4223065e-12),
    24: (0.0, 0.0, -1.4524716e-04, 4.0453268e-05, -3.4384459e-06, -1.8524677e-08, 1.820492e-08, -3.5828397e-10, -4.3555141e-11, 4.8895266e-13, 5.6568011e-14),
    25: (0.0, 0.0, -1.0149458e-04, 1.7019957e-05, 1.5504919e-06, -4.6722636e-07, 2.4336798e-08, 1.3179759e-09, -1.3035736e-10, -1.321871e-13, 1.4069497e-13),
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
