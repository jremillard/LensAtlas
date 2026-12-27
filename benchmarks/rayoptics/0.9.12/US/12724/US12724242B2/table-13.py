"""US12724242B2/table-13: camera lens, 8 elements, 11.361 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.361 / 1.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -21.942, None),  # 1: stop
    (15.913, 0.871, (1.5891, 61.25)),
    (9.438, 3.529, None),
    (55.161, 0.922, (1.7552, 27.55)),
    (221.022, 16.037, None),  # 5
    (13.034, 2.688, (1.6192, 63.85)),
    (-12.369, 0.199, None),
    (21.295, 0.5, (1.497, 81.59)),
    (-3796.563, 0.079, None),
    (-341.635, 7.764, (1.7618, 26.61)),  # 10
    (6.062, 1.97, None),
    (25.554, 2.71, (1.8513, 40.1)),
    (-445.514, 0.08, None),
    (9.087, 1.01, (1.734, 51.49)),
    (22.081, 1.077, None),  # 15
    (-19.032, 0.921, (2.1042, 17.02)),
    (-2545625.146, 0.198, None),
    (0.0, 0.9, (1.5168, 64.21)),
    (0.0, 0.199, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    6: (5.3173, -3.9655e-04, -1.396e-05, 7.1421e-07, -6.8632e-08, 1.8423e-09, -4.3182e-11, 6.0836e-13, 4.0757e-14, -2.6624e-15),
    7: (-0.66883, 2.2442e-04, -5.4342e-06, 2.9909e-07, -2.8813e-08, 8.2019e-10, -5.0054e-12, -8.5748e-14, -6.2726e-15, -7.049e-17),
    12: (11.023, 1.618e-03, 1.1849e-05, -2.0244e-08, -1.3678e-08, -1.2432e-09, 2.8152e-11, 2.603e-12, -2.9068e-16, -2.351e-15),
    13: (-88.142, 1.8916e-03, 2.6446e-05, 2.3877e-06, -2.9583e-08, -1.5009e-10, 9.1714e-11, -2.6529e-12, -6.7304e-13, 3.5102e-14),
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
