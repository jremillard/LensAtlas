"""US10935764B2/embodiment-2: miniature camera lens, 6 elements, 4.26 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.26 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (1.967, 0.46, (1.5449, 55.93)),
    (9.01, 0.04, None),
    (5.131, 0.216, (1.8467, 23.78)),
    (3.843, 0.406, None),  # 5
    (-4.003, 0.23, (1.6713, 19.24)),
    (-12.637, 0.081, None),
    (5.853, 0.485, (1.5352, 56.09)),
    (-19.093, 0.68, None),
    (10.495, 0.604, (1.5352, 56.09)),  # 10
    (-2.021, 0.759, None),
    (-1.979, 0.33, (1.7292, 54.68)),
    (6.961, 0.233, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.21198, 1.2223e-02, 8.608e-03, -1.6711e-02, 1.8724e-02, -4.3302e-03, -1.9495e-03, 3.0442e-03),
    3: (-411.94, -9.8746e-03, -2.9976e-03, 2.9985e-02, -8.7876e-04, -1.0958e-02, 1.298e-02, -1.6897e-04),
    4: (-74.694, -3.115e-02, 5.5428e-03, 1.9274e-02, 9.9069e-03, -5.2027e-03, -7.6277e-03, 4.53e-03),
    5: (1.2675, -5.9321e-02, 3.126e-03, 1.1638e-02, -1.0591e-02, -7.361e-03, 7.7111e-03, -5.5357e-03),
    6: (11.475, -1.3746e-02, -3.878e-02, -5.5419e-03, 2.7582e-02, -1.351e-02, -3.2558e-02, 2.7609e-02),
    7: (89.584, -6.4278e-02, 3.2297e-02, 1.9087e-02, -1.6106e-02, 4.5135e-03, -2.7519e-03, 2.1876e-03),
    8: (-56.517, -1.1542e-01, 5.3499e-02, -3.1241e-03, -2.7471e-03, 1.0103e-04, 5.6029e-04, 1.1332e-05),
    9: (108.13, -9.1668e-02, -1.2228e-03, 1.9024e-03, 1.9573e-03, -1.0888e-03, -6.8364e-05, 5.82e-04),
    10: (0.0, -3.2781e-02, 5.3805e-03, -3.799e-03, 4.3697e-04, -5.9985e-05, -1.3391e-05, 6.7622e-06),
    11: (-0.36801, 4.2269e-02, 4.1181e-03, -1.9043e-03, 2.6861e-04, -2.1025e-06, 2.9616e-08, -2.0432e-07),
    12: (-4.6077, -4.0514e-02, 7.7484e-03, 9.7359e-05, -6.5294e-05, -6.8323e-06, 1.4109e-06, -5.2073e-08),
    13: (3.8237, -3.5975e-02, 3.916e-03, -2.6871e-04, 4.2614e-06, -4.4022e-06, 8.1034e-07, -4.025e-08),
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
