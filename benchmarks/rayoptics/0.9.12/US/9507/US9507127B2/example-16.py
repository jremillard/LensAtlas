"""US9507127B2/example-16: camera lens, 7 elements, 4.88 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.003, 0.9, (1.5891, 61.1)),  # 1
    (3.9455, 2.8, None),
    (-11.8641, 3.5, (1.9037, 31.3)),
    (-6.5817, 0.3, None),
    (16.9575, 2.7, (1.5316, 55.5)),  # 5
    (-10.476, 0.2, None),
    (0.0, 0.7, None),  # 7: stop
    (-6.1023, 0.8, (1.6335, 23.6)),
    (9.3048, 0.6, None),
    (9.3932, 2.8, (1.5316, 55.5)),  # 10
    (-8.0869, 0.1072, None),
    (8.3763, 3.75, (1.5891, 61.1)),
    (-10.8731, 0.88, None),
    (-10.762, 0.8502, (1.6335, 23.6)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.64752, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (-2.1138382, -3.476993e-03, -1.4223212e-04, -1.058136e-05, -8.1360916e-08, -1.4896773e-12, 6.4283816e-10, 5.7828276e-10, -3.9650081e-11, -1.2631232e-12),
    6: (7.7954059, -1.5265484e-03, -2.0468882e-04, 7.3822399e-06, 3.7821209e-07, 9.2017008e-08, 9.4621626e-09, -1.8408636e-09, -5.9800502e-11, 1.0248657e-11),
    8: (-14.920021, 4.2721162e-03, -2.7483897e-04, 2.0464966e-06, 1.2031986e-06, 5.9632645e-08, -2.6120073e-08, -6.9128631e-10, 5.5257486e-10, -3.7507223e-11),
    9: (-1.0, 1.2173078e-03, 5.0751214e-04, -1.1298208e-05, -1.0993132e-07, -5.3080984e-08, -7.895602e-09, 1.4928516e-09, -6.2921663e-11, -3.5989278e-12),
    10: (0.0, -8.7145767e-03, 9.5934935e-04, -2.9885231e-05, 1.2852898e-06, -2.0799345e-08, 1.5627358e-09, -4.0966708e-11, 5.5290144e-11, -7.0592798e-12),
    11: (-14.477239, -3.6226975e-03, 1.5953523e-04, -3.5700242e-06, 4.4833332e-08, 9.1264588e-10, -7.9172033e-10, -1.7983636e-11, -1.086393e-11, 1.8617632e-12),
    14: (10.103399, 7.3743944e-04, -1.2354179e-06, 6.8254553e-06, -1.981187e-07, 8.7061914e-08, 1.587096e-08, -3.236649e-09, -2.4725942e-11, 2.1052658e-11),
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
