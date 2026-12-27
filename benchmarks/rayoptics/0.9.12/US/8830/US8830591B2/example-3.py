"""US8830591B2/example-3: miniature camera lens, 5 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 112.233
STOP = 1  # not given in the patent
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.496, 0.2721, (1.53389, 56)),  # 1: stop
    (0.5448, 0.1711, None),
    (1.0058, 0.5523, (1.63351, 23.6)),
    (-1.1456, 0.1526, None),
    (-0.6296, 0.3314, (1.63351, 23.6)),  # 5
    (0.6907, 0.0463, None),
    (0.5267, 0.5523, (1.53389, 56)),
    (-0.6194, 0.2209, None),
    (0.0, 1.3256, (1.51633, 64.1)),
    (0.0, 0.2209, None),  # 10
    (1.5596, 0.4419, (1.53114, 55.4)),
    (0.0, 0.0442, None),
    (0.0, 0.1547, (1.52308, 58.6)),
    (0.0, -0.009512, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0, -6.3938e-02, 2.3839e-01, -5.8788e-01, 6.0119e-01, 5.9172e-01, 2.5187e-02, -1.9905e+00, -3.0675e+00, 1.4862e+00, 1.0985e+01, -2.0291e+00, -3.6873e+00, -9.4957e+00, -1.7928e+00, 1.4759e+00, 8.7978e+00, 1.062e+01, -1.2186e+01),
    2: (-1.0, 8.5279e-03, -3.1322e-01, -4.8217e-01, 1.1343e+00, 3.2947e-01, 1.4836e+00, -4.8478e-01, -2.6282e+00, -5.1535e+00, 1.9965e+00, 1.3015e+00, -7.4513e+01, -5.4841e+01, 1.9019e+01, 1.0904e+02, 2.5688e+02, 8.1201e+02, -1.228e+03),
    3: (-1.0, 1.0235e-02, 1.9898e-01, 8.1627e-02, -2.4791e+00, 6.0253e+00, 5.2586e+00, -2.4802e+00, -1.0119e+01, -1.6278e+01, -3.4557e+00, -4.3146e+00, 2.1336e+01, 3.9074e+01, -3.4298e+01, 1.4065e+02, -5.1982e+02, 3.8813e+02, 8.4968e+01),
    4: (-1.0, 6.1623e-02, 2.1759e+00, 2.4852e-01, -8.7297e+00, 4.1127e+00, 1.8852e+01, 5.0873e+01, 4.0578e+01, -2.284e+02, -1.0527e+03, -9.7e+02, 4.0555e+02, 4.2193e+03, 3.4181e+04, -8.0023e+03, -9.3081e+04, -4.4599e+04, 1.3752e+05),
    5: (-1.0, -1.8151e-01, 7.4362e+00, -2.3854e+01, 2.3027e+01, 1.3546e+01, -5.2929e+01, -1.4324e+02, 4.0429e+02, 5.7222e+02, 1.9152e+03, -2.6061e+04, -2.7748e+04, 2.8293e+05, -2.8766e+05, 7.4777e+04, -2.4972e+05, 4.1865e+05, -5.5892e+05),
    6: (-1.0, -2.3105e-01, -1.5997e+00, -1.959e+00, 6.1737e+00, 1.739e+01, -1.4302e+01, -6.7493e+01, -7.273e+01, 3.4282e+01, 2.6253e+02, 4.7939e+02, 1.2086e+03, 2.6507e+03, -9.8084e+03, -2.4161e+04, -2.3994e+04, 2.0988e+05, -1.7126e+05),
    7: (-1.0, -1.3755e-01, -4.5652e+00, 4.4826e+00, 1.1065e+01, -6.2771e+00, -2.274e+01, -2.4017e+01, 2.4187e+01, 8.9103e+01, 8.8802e+01, 6.8962e-01, -6.3127e+01, -5.2264e+02, -8.5762e+02, 1.377e+01, 3.5733e+03, -2.1751e+03, 3.9176e+02),
    8: (-1.0, 2.9392e-02, -4.0762e-01, 7.6293e-01, -8.2829e-01, -8.2785e-01, 8.2969e-01, -1.3856e+00, 1.5215e+01, 1.2386e+01, -2.3312e+01, -7.5298e+01, 2.5872e+01, 1.1637e+01, 2.2482e+02, 6.1472e+02, 1.5481e+02, -3.5649e+03, 2.6095e+03),
    11: (2.3915, 0.0, -9.4994e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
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
