"""US9417438B2/embodiment-9: wide-angle lens, 5 elements, 2.12 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -200.0
STOP = 3
EPD = 2.12 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.854, 0.442, (1.639, 23.5)),  # 1
    (14.987, 0.451, None),
    (0.0, 0.06, None),  # 3: stop
    (-28.886, 0.478, (1.544, 55.9)),
    (-41.5, 0.03, None),  # 5
    (2.392, 0.419, (1.639, 23.5)),
    (4.064, 0.075, None),
    (-4.251, 1.16, (1.544, 55.9)),
    (-0.572, 0.074, None),
    (1.361, 0.31, (1.639, 23.5)),  # 10
    (0.485, 0.7, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.423, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 1.2912e-01, -4.7877e-02, 4.0942e-02, -9.1723e-03, -8.9965e-04, 2.6915e-03, 0.0),
    2: (-28.871, 2.3923e-01, -1.7718e-01, 1.9303e-01, 5.8565e-02, -1.3972e-01, 0.0, 0.0),
    4: (-33.063, -8.7322e-02, -2.7961e-01, 1.3835e+00, -6.8295e+00, 0.0, 0.0, 0.0),
    5: (50.0, -2.6886e+00, 9.0136e+00, -1.9549e+01, 2.3215e+01, -1.4381e+01, 4.5797e-02, 0.0),
    6: (-66.561, -1.916e+00, 4.6498e+00, -6.4659e+00, 3.8288e+00, -2.2262e+00, 3.298e+00, 0.0),
    7: (11.974, -2.4148e-01, -5.8156e-01, 2.3682e+00, -3.5671e+00, 2.4531e+00, -6.3835e-01, 0.0),
    8: (-76.55, -2.3226e-02, -4.1066e-01, 1.6385e+00, -2.381e+00, 1.6232e+00, -4.2683e-01, 0.0),
    9: (-2.4305, 3.078e-02, -7.2879e-01, 1.5394e+00, -1.6084e+00, 8.5506e-01, -1.7403e-01, 0.0),
    10: (-21.86, -7.2591e-02, -1.8415e-01, 4.3472e-01, -4.6549e-01, 2.4888e-01, -6.5704e-02, 6.9194e-03),
    11: (-4.4814, -1.9785e-01, 1.8682e-01, -1.2962e-01, 5.1982e-02, -1.2037e-02, 1.5261e-03, -8.5126e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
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
    sm.ifcs[-1].profile_cv = 1 / IMAGE_RADIUS
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
