"""US10698182B2/example-5: camera lens, 10 elements, 18.539 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 18.539 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.49743, 1.0, (1.71174, 52.91)),  # 1
    (11.49424, 5.18, None),
    (26.54448, 2.456, (1.5168, 64.2)),
    (94.2617, 3.5, None),
    (-108.93185, 1.51, (1.61708, 33.87)),  # 5
    (13.29261, 4.0, (1.883, 39.22)),
    (-40.04275, 4.1, None),
    (0.0, 4.435, None),  # 8: stop
    (-22.88672, 2.085, (1.73077, 40.5)),
    (-100.0, 0.4, None),  # 10
    (0.0, 4.553, (1.75449, 53.31)),
    (-11.62822, 0.62, (1.60818, 37.18)),
    (33.88938, 5.0, (1.78654, 49.35)),
    (-15.31297, 2.0, None),
    (-199.97329, 0.54, (1.77513, 26.24)),  # 15
    (31.48223, 6.475, None),
    (90.02046, 2.1, (1.618, 63.33)),
    (0.0, 11.003, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.001, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 5.3606594e-04, -5.6078921e-04, 3.3774648e-04, -1.0276433e-04, 1.0550517e-05, 2.5595755e-06, -7.9875431e-07, 2.4728005e-08, 1.5511262e-08, -1.6566863e-09, -9.5003171e-11, 2.093582e-11, -2.3901723e-13, -8.9681366e-14, 3.1883731e-15, 4.3179666e-17, 0.0, 0.0),
    4: (0.0, -7.9030322e-19, -1.6356097e-04, 1.6522255e-04, -6.0963226e-05, 6.1380484e-06, 2.1244755e-06, -5.7362891e-07, -7.0545237e-09, 1.5103084e-08, -8.2829577e-10, -1.8599761e-10, 1.6747148e-11, 1.0712189e-12, -1.2737397e-13, -2.1977196e-15, 3.4252315e-16, 0.0, 0.0),
    9: (0.0, 2.5097885e-05, 1.4335917e-04, -5.7605432e-05, 3.5275058e-05, -4.331068e-06, -2.8340339e-06, 6.7894204e-07, 1.1128504e-07, -4.7933642e-08, -8.50599e-10, 1.8931647e-09, -9.5353809e-11, -4.0205855e-11, 2.4208992e-12, 4.8740687e-13, 4.880304e-14, -2.1080645e-14, 1.2929467e-15),
    10: (0.0, 3.5069803e-04, 7.1671745e-05, 1.5195903e-05, 3.5704519e-05, -1.0265706e-05, -2.5834907e-06, 1.2422874e-06, 5.5504231e-08, -7.617356e-08, 2.8367934e-09, 2.6403771e-09, -2.094528e-10, -5.3015453e-11, 5.5905349e-12, 5.6230981e-13, -6.8796588e-14, -2.5677751e-15, 3.412553e-16),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
