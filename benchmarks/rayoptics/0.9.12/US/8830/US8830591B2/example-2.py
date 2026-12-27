"""US8830591B2/example-2: miniature camera lens, 4 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 103.282
STOP = 1  # not given in the patent
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-0.5002, 0.1017, (1.48999, 65.4)),  # 1: stop
    (0.6501, 0.1856, None),
    (0.645, 0.4622, (1.58499, 42.7)),
    (-1.1337, 0.7268, None),
    (-1.2103, 0.4066, (1.58501, 61.7)),  # 5
    (-0.6938, 0.2033, None),
    (0.0, 1.2199, (1.51633, 64.1)),
    (0.0, 0.2033, None),
    (1.4352, 0.4066, (1.53114, 55.4)),
    (0.0, 0.0407, None),  # 10
    (0.0, 0.1423, (1.52308, 58.6)),
    (0.0, 0.023426, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0, 2.4957e-01, 1.6887e+00, -1.2878e+00, -1.8151e+00, 9.4783e-01, 2.1117e+00, -5.0946e-02, -3.2849e+00, -4.8054e-02, 1.2111e+00, 5.067e+00, 2.9455e+00, 1.3243e+00, -5.3128e+00, -1.4544e+01, -1.1459e+01, -5.4951e+00, 3.7943e+01),
    2: (-1.0, 2.0957e-01, -3.0678e+00, 4.1994e+00, 3.2259e+00, -3.9937e+00, -6.7287e+00, -1.8703e+00, 4.8003e+00, 7.2294e+00, 4.0116e+00, -1.0317e+00, -3.9868e+00, -4.7846e+00, -3.2158e+00, -6.072e-01, 3.43e+00, -2.6639e+00, 5.2699e+00),
    3: (-1.0, -5.6557e-02, -1.4619e+00, 5.4421e-01, 1.1264e+00, 9.0197e-01, 1.9702e+00, -1.2215e+00, -4.5505e+00, -1.5035e+00, -1.3233e+00, 2.9995e-01, 2.9016e+00, 3.3612e+00, 3.1478e+00, -2.1467e+00, -1.0136e+01, -1.2731e+01, 2.4133e+01),
    4: (-1.0, -7.8101e-03, 4.2878e-01, -1.1464e+00, 3.3039e-01, 1.4712e+00, 1.8975e+00, -2.2158e+00, -2.7734e+00, 1.7514e+00, 1.276e+00, -2.3061e-01, -2.4312e+00, -4.8961e+00, -4.4513e+00, -1.8596e+00, 3.9824e+00, 9.8542e+00, 1.0812e+01),
    5: (-1.0, 4.176e-02, -7.4818e-01, 1.8359e+00, -2.0487e+00, -7.1308e+00, 7.3426e+00, 1.0884e+01, 5.6818e+00, 5.7097e+00, -3.1417e+00, -1.1098e+01, -1.6121e+01, -1.7387e+01, -1.4709e+01, -7.5574e+00, 3.7151e+00, 1.7189e+01, 4.5828e+01),
    6: (-1.0, -3.7197e-02, 2.3991e-01, -2.384e+00, 6.3149e+00, -3.5279e+00, -1.3806e+01, 2.581e+00, 2.07e+01, 2.0803e+01, 1.2138e+01, -3.7655e+00, -2.1168e+01, -3.4137e+01, -3.8346e+01, -3.0539e+01, -8.4494e+00, 2.936e+01, 8.7607e+01),
    9: (-7.1085, 0.0, 3.2681e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
