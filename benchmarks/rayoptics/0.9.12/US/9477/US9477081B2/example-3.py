"""US9477081B2/example-3: wide-angle lens, 13 elements, 2.4 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 2.4 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-21474.83648, 1.686, (1.58913, 61.25)),  # 1
    (15.06697, 2.486, None),
    (16.86958, 0.802, (1.497, 81.54)),
    (6.1316, 3.269, None),
    (-31.54843, 0.802, (1.497, 81.54)),  # 5
    (5.20574, 1.66, None),
    (-52.64058, 1.751, (1.92286, 18.9)),
    (214.02928, 3.005, (1.738, 32.26)),
    (-9.47401, 0.307, None),
    (-6.2295, 2.65, (1.7725, 49.6)),  # 10
    (-10.60708, 0.916, None),
    (19.02998, 3.416, (1.804, 46.58)),
    (4.52918, 3.374, (1.60562, 43.7)),
    (-26.55282, 1.002, None),
    (0.0, 1.001, None),  # 15: stop
    (9.16758, 2.7, (1.497, 81.54)),
    (-11.22203, 0.171, None),
    (31.63062, 0.802, (1.883, 40.76)),
    (5.45241, 3.023, (1.43875, 94.93)),
    (-13.3998, 0.171, None),  # 20
    (8.20567, 3.625, (1.43875, 94.93)),
    (-6.57412, 0.805, (1.883, 40.76)),
    (-11.73505, 1.0, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 3.992, None),  # 25
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    1: (-45.18842, 2.2215434e-03, -4.6111256e-04, 4.3292428e-05, -1.8490079e-06, -2.7486071e-08, 3.4638401e-09, 3.1042712e-10, 5.4178934e-11, -1.129121e-11, 3.4480997e-13, 8.3000478e-15),
    2: (-0.39049273, 2.4170077e-03, -3.6420709e-04, 5.4029768e-06, 5.460444e-07, 4.4332667e-08, -5.373424e-10, 5.1415518e-10, 1.935728e-11, -1.3459792e-11, 4.6917769e-13, 2.6923755e-15),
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
print(json.dumps(out))
