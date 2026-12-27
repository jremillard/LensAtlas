"""US10215955B2/embodiment-5: wide-angle lens, 5 elements, 2.64 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.64 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.599, 0.41, (1.544, 55.9)),  # 1
    (3.945, 0.046, None),
    (0.0, 0.168, None),  # 3: stop
    (-8.423, 0.427, (1.544, 55.9)),
    (-1.731, 0.038, None),  # 5
    (-9.617, 0.288, (1.66, 20.4)),
    (9.755, 0.286, None),
    (-1.446, 0.895, (1.544, 55.9)),
    (-0.683, 0.045, None),
    (3.353, 0.571, (1.58, 35.1)),  # 10
    (0.734, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.56816, -3.1789e-02, -3.8803e-02, -2.9993e-03, -2.2061e-01, 0.0, 0.0, 0.0),
    2: (-88.815, 1.1234e-01, -4.782e-01, 1.3145e-01, -9.6545e-03, 0.0, 0.0, 0.0),
    4: (-13.651, -1.2665e-01, -1.5521e-01, -8.3604e-02, -2.0529e+00, 2.9565e+00, 0.0, 0.0),
    5: (0.39113, -4.232e-01, 3.5705e-01, 1.2803e+00, -6.4127e+00, 6.1547e+00, 0.0, 0.0),
    6: (49.983, -6.9404e-01, 1.068e+00, -3.3843e+00, 9.1147e+00, -1.8272e+01, 1.3836e+01, 0.0),
    7: (-23.891, -2.7415e-01, 1.2349e-02, 2.1861e-01, -3.5417e-01, 1.4377e-01, 5.4273e-02, 0.0),
    8: (-0.14673, -7.943e-02, 3.4096e-01, -1.9295e+00, 4.4606e+00, -4.6179e+00, 2.3204e+00, -4.6289e-01),
    9: (-1.5745, 2.1687e-01, -8.9576e-01, 1.6425e+00, -2.0494e+00, 1.5667e+00, -6.224e-01, 9.8032e-02),
    10: (-5.8149, -1.4459e-01, 2.2401e-02, 7.1447e-03, -1.5047e-04, -2.8436e-03, 6.4937e-04, 0.0),
    11: (-4.7737, -8.3174e-02, 3.51e-02, -1.2386e-02, 3.2811e-03, -6.1646e-04, 6.6035e-05, -2.9173e-06),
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
