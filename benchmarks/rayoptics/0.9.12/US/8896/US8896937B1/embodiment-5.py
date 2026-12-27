"""US8896937B1/embodiment-5: miniature camera lens, 4 elements, 1.33 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.33 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.006, None),  # 1: stop
    (1.626, 0.338, (1.542, 62.9)),
    (-0.998, 0.185, None),
    (-0.514, 0.2, (1.634, 23.8)),
    (-0.91, 0.03, None),  # 5
    (-0.806, 0.334, (1.544, 55.9)),
    (-0.436, 0.03, None),
    (0.577, 0.21, (1.544, 55.9)),
    (0.34, 0.42, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.177, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.1184, -7.4737e-01, -2.4987e-01, -5.986e+01, 3.6155e+01, 0.0, 0.0, 0.0),
    3: (-3.9906, -2.3852e+00, 3.6883e+00, -4.0817e+01, 7.6774e+01, 0.0, 0.0, 0.0),
    4: (-11.354, -9.4453e+00, 7.1538e+01, -2.1755e+02, -7.9003e+02, 8.3322e+03, -1.7507e+04, 0.0),
    5: (-26.04, 1.885e+00, -3.9635e+01, 3.2246e+02, -1.3713e+03, 2.9114e+03, -2.4459e+03, 0.0),
    6: (0.13419, 8.9418e+00, -8.3021e+01, 4.9341e+02, -1.8318e+03, 4.178e+03, -5.2572e+03, 2.6696e+03),
    7: (-5.3272, -2.442e+00, 1.8778e+01, -6.7652e+01, 2.3821e-01, 8.0443e+02, -2.0512e+03, 1.5428e+03),
    8: (-4.6648, -2.9494e-01, -1.7262e+00, 3.0695e+00, 1.341e+00, -7.0441e+00, 6.2124e+00, -1.8336e+00),
    9: (-3.6411, -3.6458e-01, -6.4441e-01, 2.3928e+00, -3.5202e+00, 2.8294e+00, -1.2041e+00, 2.109e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
