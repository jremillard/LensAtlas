"""US11237362B2/embodiment-7: wide-angle lens, 4 elements, 0.95 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.95 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.395, 0.253, (1.545, 56.1)),  # 1
    (2.955, 0.168, None),
    (0.0, 0.112, None),  # 3: stop
    (-3.351, 0.809, (1.544, 56)),
    (-1.057, -0.203, None),  # 5
    (0.0, 0.233, None),
    (1.224, 0.99, (1.544, 56)),
    (-0.408, 0.075, None),
    (-0.291, 0.441, (1.669, 19.4)),
    (-0.648, 0.43, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.329, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-73.258, 8.8403e-01, 4.7153e+00, -4.9595e+01, 2.2657e+02, -5.517e+02, 6.9765e+02, -3.6117e+02, 0.0, 0.0),
    2: (0.0, 4.4739e+00, 1.7968e+01, -5.7581e+02, 8.0448e+03, -6.2731e+04, 3.8961e+05, -1.1506e+06, 0.0, 0.0),
    4: (0.0, 9.1663e-01, 2.6656e+00, -1.3068e+01, -2.1192e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.1295e+00, 1.026e+01, -5.1203e+01, 1.4509e+02, -2.1583e+02, 1.2868e+02, 0.0, 0.0, 0.0),
    7: (-20.176, 1.6627e-01, 3.6505e+00, -2.6797e+01, 9.8058e+01, -2.1525e+02, 2.784e+02, -1.913e+02, 5.2157e+01, 0.0),
    8: (-4.6797, -2.0211e+00, 1.604e+01, -7.3484e+01, 1.8966e+02, -2.7274e+02, 1.9694e+02, -4.3262e+01, -1.1814e+01, 0.0),
    9: (-2.3712, -1.9775e-01, 6.6611e+00, -3.4205e+01, 6.3784e+01, 3.1014e+01, -3.2797e+02, 5.5774e+02, -4.1361e+02, 1.1716e+02),
    10: (-0.92305, 1.1977e+00, 8.851e-02, -3.0662e+00, 5.9913e+00, -8.8102e+00, 2.4985e+01, -5.2214e+01, 4.9957e+01, -1.7442e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
