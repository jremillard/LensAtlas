"""US7154681B2/embodiment-1: camera lens, 4 elements, 8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # the stop is 0.699894 in front of it, no result depends on that
EPD = 8 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (-3.036816, 0.00712347, 0.00128251, -0.00039201, 2.74804e-05),
    5: (-1.27297, 0.0316559, -0.00206908, 0.000135497, -2.71882e-06),
    6: (-27424.34265, 0.0124892, -0.00307594, 0.000319345, -1.54128e-05),
    7: (-95.01316, 0.00138854, -0.000567442, 3.30566e-05, -1.00075e-06),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.93233, 2.6, (1.8042, 46.5)),  # 1: stop
    (-3.68278, 0.22, (1.8052, 25.5)),
    (-64.16896, 0.617214, None),
    (-2.26731, 1.48296, (1.53, 56)),
    (-2.85858, 0.834626, None),  # 5
    (-872.8189, 2.598194, (1.53, 56)),
    (11.89598, 0.643065, None),
    (0.0, 0.55, (1.5168, 64.2)),
    (0.0, 0.385585, None),
    (0.0, 0.55, (1.5168, 64.2)),  # 10
    (0.0, 0.385585, None),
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
