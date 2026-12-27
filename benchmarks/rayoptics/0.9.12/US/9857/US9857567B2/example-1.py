"""US9857567B2/example-1: wide-angle lens, 6 elements, 2.4 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.4 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.1637, 1.5072, (1.72916, 54.68)),  # 1
    (4.3357, 1.9262, None),
    (-22.0674, 1.5028, (1.53112, 55.3)),
    (3.1542, 2.0548, None),
    (79.1625, 3.0315, (1.834, 37.34)),  # 5
    (-8.1095, 1.5685, None),
    (0.0, 0.8554, None),  # 7: stop
    (73.7537, 1.9088, (1.53112, 55.3)),
    (-8.8845, 0.1076, None),
    (4.1251, 1.86, (1.53112, 55.3)),  # 10
    (-3.011, 0.1013, None),
    (-4.5243, 1.5, (1.95906, 17.47)),
    (-22.9887, 3.4699, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-638.80907, -2.0669099e-18, 1.4380625e-02, 2.8980451e-04, -1.8035031e-03, -4.0483864e-04, 3.0404371e-04, 5.9951858e-05, -3.4519061e-05, -5.4051637e-06, 2.5613476e-06, 3.0706269e-07, -1.2148328e-07, -1.0506269e-08, 3.4595272e-09, 1.9856391e-10, -5.2666556e-11, -1.5921881e-12, 3.1858511e-13),
    4: (-0.09545104, -5.8223475e-18, 3.3027545e-02, -4.2906902e-04, -2.2251616e-03, -3.0782956e-03, 1.404547e-03, 5.1032704e-04, -1.1641892e-04, -3.8655989e-05, -4.8313075e-05, 1.1246354e-06, 1.4323344e-05, 4.2820777e-08, -1.8150488e-06, -1.953658e-09, 1.1513508e-07, -3.5292782e-11, -2.9165384e-09),
    8: (-2686.6241, -4.4487105e-17, -5.9278717e-05, 6.0880794e-04, 8.012273e-04, -9.6855187e-04, -5.4422072e-04, 8.0391016e-05, 1.4965159e-04, -1.7324213e-05, -1.972984e-05, 1.9602881e-06, 1.4481259e-06, -1.1062737e-07, -6.1396583e-08, 3.1157271e-09, 1.4100682e-09, -3.4967751e-11, -1.3620941e-11),
    9: (7.4981204, -1.4938872e-19, -2.0425054e-02, -1.7779162e-03, 1.2469331e-02, -4.5974803e-04, -3.6362959e-03, 2.1385286e-05, 6.4087785e-04, -2.5451216e-06, -6.8693765e-05, 3.7196794e-07, 4.5900158e-06, -2.6524069e-08, -1.8749492e-07, 9.1471149e-10, 4.2807384e-09, -1.2341116e-11, -4.1845315e-11),
    10: (-0.3562141, 2.0116759e-18, -2.3485358e-02, 1.4560556e-03, 1.2956495e-02, -1.7517988e-03, -4.3139127e-03, 6.5617634e-04, 9.5946722e-04, -1.4363346e-04, -1.4259928e-04, 1.9100862e-05, 1.3443779e-05, -1.5188692e-06, -7.4642904e-07, 6.6647968e-08, 2.1520824e-08, -1.2440238e-09, -2.3651365e-10),
    11: (-0.12609608, -6.9002226e-18, 4.4979777e-03, 1.1550579e-02, -4.8564808e-03, -5.5819804e-03, 3.8230974e-03, 2.342167e-03, -1.8433968e-03, -5.9272795e-04, 5.3523446e-04, 9.2574531e-05, -9.6011554e-05, -8.8097932e-06, 1.0367141e-05, 4.6749657e-07, -6.1338478e-07, -1.06169e-08, 1.5221997e-08),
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
