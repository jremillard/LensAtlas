"""US9726867B2/example-2: wide-angle lens, 10 elements, 4.14 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 4.14 / 1.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.7341, 1.1054, (1.58313, 59.38)),  # 1
    (13.0911, 6.1336, None),
    (110.4658, 1.1, (1.63854, 55.38)),
    (10.8817, 10.6009, None),
    (-31.0454, 2.7725, (1.497, 81.54)),  # 5
    (17.6271, 2.6615, (1.69895, 30.13)),
    (263.9315, 14.5117, None),
    (0.0, 8.6343, None),  # 8: stop
    (18.6916, 1.4475, (1.58313, 59.46)),
    (33.872, 0.2671, None),  # 10
    (17.2484, 4.6397, (1.497, 81.54)),
    (-17.2484, 0.1, None),
    (-66.8501, 0.71, (1.48749, 70.23)),
    (8.1704, 4.7447, (1.497, 81.54)),
    (-19.1018, 0.1001, None),  # 15
    (38.6208, 0.71, (1.801, 34.97)),
    (7.2863, 5.0, (1.497, 81.54)),
    (-123.346, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 5.6484, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    9: (1.0020286, 0.0, 4.9313365e-05, -1.3890819e-05, -1.696258e-06, 1.2139815e-06, -2.4774312e-07, -1.0428084e-08, 2.8732969e-09),
    10: (5.0276367, 3.1583495e-19, 2.5757255e-04, -3.5694604e-05, 4.470471e-06, 1.0285347e-06, -4.2314109e-07, 1.904526e-08, 1.507889e-09),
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
