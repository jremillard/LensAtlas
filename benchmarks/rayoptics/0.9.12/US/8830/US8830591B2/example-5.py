"""US8830591B2/example-5: miniature camera lens, 5 elements, 1 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 107.034
STOP = 1  # not given in the patent
EPD = 1 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-0.5704, 0.3624, (1.53389, 56)),  # 1: stop
    (-4.7084, 0.1443, None),
    (2.7052, 0.5268, (1.63351, 23.6)),
    (-1.3277, 0.434, None),
    (-0.653, 0.3161, (1.63351, 23.6)),  # 5
    (3.2391, 0.0421, None),
    (0.7399, 0.5268, (1.53389, 56)),
    (-0.8568, 1.5802, None),
    (1.4952, 0.4214, (1.53389, 56)),
    (0.0, 0.0421, None),  # 10
    (0.0, 0.1475, (1.52308, 58.6)),
    (0.0, -0.0087, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0, -6.9584e-02, 4.5257e+00, -6.6832e+00, 1.0951e-01, 4.3919e+00, 4.7384e+00, -4.5634e+00, -1.0519e+01, -3.456e+00, 2.1339e+01, 4.5836e+00, -1.386e+01, -2.8313e+00, 1.9219e+00, -6.97e+00, 1.1837e+00, 1.5381e+01, -8.565e+00),
    2: (-1.0, -1.8962e-02, 3.2738e+00, -4.1575e+00, 3.3593e+00, -2.9727e+00, -5.6278e+00, 1.382e+01, 4.0903e+01, 1.8922e+01, -1.0914e+02, -1.7562e+02, -1.2283e+02, 3.2921e+02, 6.0658e+02, 3.8921e+01, -1.0736e+03, 1.5407e+02, 2.8389e+02),
    3: (-1.0, -1.1185e-01, 8.5566e-01, -1.2298e+00, -4.8532e+00, 1.3715e+01, 1.2008e+01, -2.2228e+01, -2.4671e+01, -9.5568e+00, 6.3496e+01, 5.3931e+01, -1.0409e+02, -2.3959e+01, -1.2742e+02, 3.3589e+02, -6.5428e+02, 1.309e+03, -8.5624e+02),
    4: (-1.0, -1.7964e-01, 2.199e+00, -6.9366e+00, 1.716e+00, 4.7631e+01, -1.4445e+01, -2.4968e+02, -1.2902e+02, 8.3329e+02, 2.203e+03, -8.8354e+02, -1.0162e+04, -1.7459e+04, 5.6657e+04, 2.4903e+04, -9.4788e+04, -4.4737e+03, 4.7562e+04),
    5: (-1.0, -2.0654e-01, 7.1876e+00, -1.9522e+01, 4.2954e+00, 1.4693e+02, -2.8609e+02, -4.1942e+02, 3.1326e+02, 3.3784e+03, 1.0618e+04, -4.4986e+04, -8.0947e+04, 4.7916e+05, -6.3922e+05, 3.6588e+05, -5.8137e+05, 1.0453e+06, -5.7846e+05),
    6: (-1.0, -9.4168e-02, 1.9635e+00, -2.6073e+00, -1.0572e+01, 1.5162e+01, 3.287e+01, -1.201e+01, 2.6229e+01, 5.0531e+01, -9.5554e+02, -2.0835e+03, 2.0203e+03, 1.6951e+04, 8.5121e+03, -4.7177e+04, -1.3379e+05, 3.336e+05, -1.8162e+05),
    7: (-1.0, -1.4146e-01, 3.0825e-01, -9.2017e+00, 1.9195e+01, 2.2816e+00, -1.3292e+01, -4.9838e+01, 3.6145e+01, 4.9264e+01, 1.0164e+02, -1.6304e+02, -2.3684e+02, 2.9903e+02, -4.6855e+02, 5.6112e+02, 6.0489e+03, -1.4003e+04, 8.0931e+03),
    8: (-1.0, 4.1401e-02, -5.1101e-01, 1.2539e+00, 7.3307e-01, -7.3582e+00, -5.2324e+00, 1.4493e+01, 5.3223e+01, 3.1313e+01, -1.4418e+02, -2.5607e+02, 2.5626e+01, 2.2177e+02, 4.7799e+02, 1.4546e+03, 1.5656e+02, -6.9538e+03, 5.0376e+03),
    9: (-1.083125, 0.0, 1.4545e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
