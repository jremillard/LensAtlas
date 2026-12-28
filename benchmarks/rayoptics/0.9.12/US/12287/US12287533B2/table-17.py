"""US12287533B2/table-17: wide-angle lens, 7 elements, 2.002 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.002 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.7265, 1.1, (1.76, 49.6)),  # 1
    (5.7077, 3.1997, None),
    (15.8137, 0.82, (1.7, 54.57)),
    (3.1668, 3.0755, None),
    (-4.6535, 3.0, (1.59, 62.25)),  # 5
    (-50.8287, 0.4902, None),
    (3.6532, 2.3, (1.62, 63.41)),
    (-8.0919, 0.0181, None),
    (0.0, 0.4594, None),  # 9: stop
    (10.4424, 4.55, (1.51, 81.59)),  # 10
    (-2.3503, 1.3, (1.78, 25.72)),
    (12.3138, 2.5, (1.59, 61.25)),
    (-3.0649, 0.1481, None),
    (0.0, 0.55, (1.52, 64.21)),
    (0.0, 2.0662, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-3.107, 8.5434e-05, 2.2651e-05, -4.3677e-07, 2.6059e-10, -2.2678e-11),
    4: (-0.0065, -3.2602e-03, 2.5001e-04, -3.2921e-05, 1.4972e-06, 3.2952e-08),
    5: (-5.9622, -8.6137e-03, 5.8817e-04, -1.4404e-04, 6.1391e-06, -2.1499e-07),
    6: (270.0, -2.3989e-04, -2.6702e-04, 1.4565e-05, -1.4971e-06, 3.5398e-08),
    7: (-0.5416, 2.8151e-04, 2.1042e-04, 5.1514e-06, 3.1967e-06, 1.2266e-07),
    8: (-18.4, 9.704e-04, 9.141e-04, -6.3571e-05, 1.3067e-05, 1.1287e-06),
    13: (-2.55, -1.1704e-03, -1.8739e-04, 4.9203e-05, -6.1238e-07, 2.5049e-07),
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
