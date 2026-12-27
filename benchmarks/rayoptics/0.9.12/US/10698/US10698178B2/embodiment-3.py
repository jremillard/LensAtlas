"""US10698178B2/embodiment-3: miniature camera lens, 6 elements, 6.88 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.88 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.175, 0.306, (1.907, 21.2)),  # 1
    (23.482, 0.604, None),
    (0.0, -0.584, None),  # 3: stop
    (1.785, 1.023, (1.534, 55.9)),
    (-100.0, 0.029, None),  # 5
    (5.428, 0.246, (1.642, 22.5)),
    (2.313, 0.828, None),
    (0.0, 1.273, None),
    (4.478, 0.273, (1.582, 30.2)),
    (1.625, 0.101, None),  # 10
    (0.0, 0.339, None),
    (16.421, 0.795, (1.669, 19.4)),
    (-4.894, 0.164, None),
    (-5.639, 0.374, (1.614, 26)),
    (-49.436, 0.3, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (61.705, 1.6073e-03, -2.1071e-04, -5.0904e-04, 1.2466e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-48.604, 2.4272e-03, -5.0036e-04, -7.5088e-04, 1.9926e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.38784, 3.3892e-03, 1.684e-02, -4.0202e-02, 5.2953e-02, -3.8937e-02, 1.4808e-02, -2.3912e-03, 0.0, 0.0),
    5: (-90.0, -1.2654e-02, 7.8608e-02, -1.3457e-01, 1.2432e-01, -6.7439e-02, 1.8671e-02, -2.0566e-03, 0.0, 0.0),
    6: (-40.974, -2.2032e-02, 1.1399e-01, -1.8282e-01, 1.7349e-01, -8.3432e-02, 1.5623e-02, 0.0, 0.0, 0.0),
    7: (-19.491, 1.5479e-01, -1.4494e-01, 1.4725e-01, -5.9847e-02, 1.1532e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-15.264, -3.2462e-01, 2.1066e-01, -2.9997e-01, 3.5397e-01, -2.4815e-01, 7.1927e-02, 0.0, 0.0, 0.0),
    10: (-3.1441, -2.7822e-01, 2.5702e-01, -2.3091e-01, 1.4911e-01, -5.7096e-02, 9.5217e-03, 0.0, 0.0, 0.0),
    12: (86.079, -5.8994e-03, -4.084e-02, 1.3394e-01, -1.7121e-01, 1.0635e-01, -3.2532e-02, 3.7101e-03, 2.3104e-04, -5.9783e-05),
    13: (-8.5611, 6.2772e-03, -5.5317e-02, 7.8932e-02, -2.7978e-02, -2.3375e-02, 2.4411e-02, -8.6298e-03, 1.3666e-03, -8.1144e-05),
    14: (-57.736, -9.2992e-02, 1.8878e-01, -2.4559e-01, 2.0222e-01, -1.0472e-01, 3.3523e-02, -6.3454e-03, 6.4364e-04, -2.6781e-05),
    15: (-90.0, -1.2387e-01, 2.3055e-01, -2.6405e-01, 1.7492e-01, -6.8053e-02, 1.545e-02, -1.954e-03, 1.2121e-04, -2.5583e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14}  # number: front surface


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
