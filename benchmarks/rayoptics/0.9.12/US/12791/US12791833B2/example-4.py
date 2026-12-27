"""US12791833B2/example-4: camera lens, 10 elements, 6.29 mm, f/5.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 6.29 / 5.59

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.3435, 1.0002, (1.7645, 49.1)),  # 1
    (2.4686, 1.6171, None),
    (-64.0782, 1.0098, (1.43875, 94.66)),
    (6.6035, 2.8977, (2.001, 29.14)),
    (-22.3682, 0.0998, None),  # 5
    (9.4359, 0.9998, (1.80518, 25.42)),
    (4.4564, 0.1432, None),
    (9.7304, 1.4911, (2.001, 29.14)),
    (0.0, 0.0998, None),
    (0.0, 0.0998, None),  # 10: stop
    (32.0987, 2.1011, (1.72916, 54.68)),
    (-5.4526, 0.1001, None),
    (-28.2581, 0.7498, (1.95906, 17.47)),
    (7.5389, 1.2589, None),
    (-20.5644, 3.3273, (1.72916, 54.68)),  # 15
    (-4.5441, 0.7498, (1.89286, 20.36)),
    (-7.8724, 0.1, None),
    (13.2951, 2.4843, (1.95906, 17.47)),
    (-297.9213, 1.0, None),
    (0.0, 1.0, (1.51633, 64.14)),  # 20
    (0.0, 3.3983, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0, -2.7711167e-17, -1.3252968e-03, 2.9673563e-05, -1.7033513e-05, 2.1785158e-06, 3.1389094e-07, -9.0719392e-09, -2.2726979e-09, 2.7146075e-11, 9.101458e-12, -5.285907e-14, -2.1669838e-14, 6.0389928e-17, 3.0536131e-17, -3.5507619e-20, -2.3532564e-20, 7.6349263e-24, 7.6457313e-24),
    2: (-1.0, -1.7195134e-16, 2.4700645e-03, -3.6667835e-04, 9.740861e-05, -1.3180785e-05, -1.2208678e-06, 6.4068048e-08, 7.5889999e-09, -2.2482109e-10, -2.7815817e-11, 5.1151435e-13, 6.2565538e-14, -7.0293404e-16, -8.4868993e-17, 5.2368515e-19, 6.3759239e-20, -1.6098434e-22, -2.0387059e-23),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
