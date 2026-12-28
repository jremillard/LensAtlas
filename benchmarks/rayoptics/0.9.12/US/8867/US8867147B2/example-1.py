"""US8867147B2/example-1: wide-angle lens, 14 elements, 18.4 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 18.4 / 1.84

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-0.8923, 6.43851e-06, -1.03467e-08, 7.31449e-11, -1.76329e-13),
    4: (-1.5549, 1.92571e-05, 2.19908e-08, -5.95114e-11, 5.24054e-13),
    24: (-191.0565, -7.21005e-06, -2.58492e-08, 3.51696e-11, 0.0),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.119, 2.5, (1.6779, 55.34)),  # 1
    (15.5, 12.56, None),
    (55.93, 2.0, (1.741, 52.64)),
    (25.916, 10.96, None),
    (-41.336, 2.0, (1.49782, 82.52)),  # 5
    (42.788, 0.1, None),
    (39.3, 6.64, (1.8044, 39.58)),
    (-166.812, 1.51, None),
    (42.931, 2.0, (1.83481, 42.71)),
    (20, 8.75, (1.62374, 47.04)),  # 10
    (-81.122, 0.1, None),
    (169.295, 3.24, (1.5168, 64.1)),
    (314.929, 4.14, None),
    (0.0, 5.67, None),  # 14: stop
    (-43.335, 1.0, (1.83481, 42.72)),  # 15
    (293.607, 0.1, None),
    (43.567, 4.62, (1.57099, 50.8)),
    (118.468, 0.1, None),
    (33.408, 1.0, (1.77279, 49.45)),
    (20, 10.42, (1.49782, 82.52)),  # 20
    (-161.758, 1.57, None),
    (35.268, 9.59, (1.49782, 82.52)),
    (-38.947, 0.1, None),
    (157.428, 1.0, (1.8061, 40.92)),
    (20, 8.77, (1.58913, 61.13)),  # 25
    (-520.433, 40.0, None),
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
