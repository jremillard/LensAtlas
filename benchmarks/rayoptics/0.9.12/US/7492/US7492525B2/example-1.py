"""US7492525B2/example-1: zoom lens, 17 elements, 38.111 mm, f/3.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 38.111 / 3.97

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 0.000247529, -3.50886e-06, 7.03335e-08, -7.84536e-10),
    13: (-2.94642, 0.000255415, -8.63166e-06, 7.23626e-07, -3.09544e-08),
    16: (-1.03315, 2.1161e-05, 3.63732e-06, -1.37529e-07, 9.73975e-10),
    19: (-12.59912, -0.00015188, -7.71e-06, 1.89496e-07, 1.91522e-10),
    27: (0.0, -0.000121598, -2.05635e-06, 5.32282e-08, 6.57147e-10),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.041, 1.2, (1.84666, 23.8)),  # 1
    (19.038, 3.311, (1.48749, 70.4)),
    (-141.582, 0.1, None),
    (20.219, 2.14, (1.8042, 46.5)),
    (174.024, 12.581, None),  # 5
    (-28.196, 0.04, (1.5194, 52.1)),
    (-38.55, 0.8, (1.762, 40.3)),
    (6.61, 1.799, None),
    (-14.056, 0.8, (1.48749, 70.4)),
    (8.564, 1.702, (1.84666, 23.8)),  # 10
    (54.745, 1.051, None),
    (0.0, 1.0, None),  # 12: stop
    (9.741, 0.04, (1.5194, 52.1)),
    (9.797, 1.148, (1.58913, 61.3)),
    (14.533, 1.01, None),  # 15
    (7.868, 0.08, (1.5194, 52.1)),
    (8.385, 2.889, (1.48749, 70.4)),
    (-28.071, 0.1, None),
    (19.185, 0.04, (1.5194, 52.1)),
    (27.029, 1.733, (1.58913, 61.3)),  # 20
    (-27.646, 0.1, None),
    (17.156, 1.285, (1.6727, 32.2)),
    (35.334, 0.8, (1.84666, 23.8)),
    (5.477, 11.253, None),
    (10.73, 1.988, (1.48749, 70.4)),  # 25
    (-56.429, 0.04, (1.5194, 52.1)),
    (-81.532, 1.744, None),
    (0.0, 0.927, (1.54892, 69.3)),
    (0.0, 0.8, None),
    (0.0, 0.5, (1.5, 64)),  # 30
    (0.0, 0.99, None),
]


def build():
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
