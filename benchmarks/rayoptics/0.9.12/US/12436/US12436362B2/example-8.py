"""US12436362B2/example-8: telephoto lens, 16 elements, 485.424 mm, f/8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 485.424 / 8.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (108.71518, 1.8, (1.90043, 37.37)),  # 1
    (68.14982, 9.988, (1.6727, 32.17)),
    (-407.9326, 0.5, None),
    (38.26411, 14.515, (1.43875, 94.66)),
    (547.61317, 5.297, None),  # 5
    (122.60621, 1.0, (1.788, 47.52)),
    (25.93859, 12.335, (1.497, 81.54)),
    (-64.96066, 1.0, (1.95001, 29.37)),
    (156.2361, 34.068, None),
    (0.0, 12.352, None),  # 10: stop
    (57.36073, 2.735, (1.58267, 46.48)),
    (-72.56969, 1.0, (1.83481, 42.74)),
    (-720.65447, 2.991, None),
    (-29.78862, 0.25, (1.59833, 20.31)),
    (-55.58265, 1.0, (1.95375, 32.32)),  # 15
    (28.09685, 1.0, None),
    (41.1374, 3.556, (1.69895, 30.05)),
    (-21.38306, 2.0, None),
    (-443.42029, 3.977, (1.75521, 27.55)),
    (-14.37076, 1.0, (1.80139, 45.45)),  # 20
    (25.7455, 3.038, None),
    (27.56668, 2.516, (1.58144, 40.91)),
    (-82.15952, 3.932, None),
    (67.13486, 3.039, (1.58144, 40.91)),
    (-20.7409, 1.0, None),  # 25
    (-20.4793, 1.0, (1.8506, 41.62)),
    (49.76156, 69.246, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.091, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    14: (0.0, -1.570405e-06, -9.2583423e-08, 3.9086708e-09, 7.5398984e-12, 2.244478e-12, 2.61095e-12, 6.8526593e-13, 9.8509472e-14, 1.0153588e-14, 1.670411e-15, -9.8842562e-16, 6.3155533e-17, -3.9268844e-19, 2.584232e-19, -2.8511867e-20, -8.4187914e-22, -2.7180669e-23),
    21: (0.0, -9.6203281e-06, -1.9180321e-07, -3.1344499e-08, 3.08842e-09, 1.9697389e-10, 4.3491299e-12, -3.2148337e-13, -4.0342024e-12, 4.4042724e-13, -2.7897312e-14, 5.6927935e-15, -1.9705658e-17, -5.2788335e-17, 3.8545797e-18, -2.6086205e-19, -1.7787196e-21, -1.2031867e-22),
    26: (0.0, 1.0310189e-05, -1.8240431e-07, 3.4291129e-08, 5.3325012e-09, 4.2691482e-10, -1.4967131e-11, -1.2868766e-11, -1.1747688e-12, 5.3742221e-13, -4.8603711e-14, -3.1218404e-15, -1.9608491e-16, -3.395826e-17, -1.5044075e-18, -3.0803645e-20, -6.9018426e-21, -3.4514917e-21),
    27: (0.0, 7.0422621e-06, 5.0217044e-07, -8.4240996e-09, -1.1770228e-09, 2.4852817e-10, 1.1350518e-10, 3.0199642e-11, -3.5827315e-13, -5.0024502e-13, -9.7646075e-14, 6.4785112e-15, -3.6236163e-16, 6.5993904e-17, -3.2713273e-18, 1.4692568e-19, -8.2082373e-21, -1.9813269e-20),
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
print(json.dumps(out))
