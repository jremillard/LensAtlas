"""US7898744B2/example-2: camera lens, 12 elements, 58 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 58 / 2.88

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-6.3148, 5.5804e-05, -1.4307e-07, 5.0263e-10, -7.7598e-13),
    8: (1.1218, -2.6928e-05, -9.4708e-08, 9.7003e-11, -2.5636e-12),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.8358, 1.3514, (1.8044, 39.57)),  # 1
    (25.1596, 3.1598, None),
    (50.568, 3.089, (1.63854, 55.48)),
    (726.7885, 0.0997, None),
    (61.6542, 2.8959, (1.834807, 42.71)),  # 5
    (-213.335, 2.62569, None),
    (114.0007, 1.2549, (1.51612, 64.03)),
    (21.4584, 5.2, None),
    (-25.9781, 1.8341, (1.62004, 36.3)),
    (45.0791, 6.2262, (1.883, 40.77)),  # 10
    (-31.6859, 12.29619, None),
    (0.0, 23.27238, None),  # 12: stop
    (279.333, 3.089, (1.49782, 82.56)),
    (-45.865, 0.0483, None),
    (55.7141, 4.5852, (1.603, 65.47)),  # 15
    (-42.3441, 1.1584, (1.84666, 23.78)),
    (-171.5862, 4.49094, None),
    (202.8956, 1.1584, (1.80518, 25.43)),
    (30.8234, 1.641, None),
    (90.5377, 1.2549, (1.801, 34.96)),  # 20
    (18.9814, 5.9849, (1.84666, 23.78)),
    (242.9593, 37.45, None),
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
