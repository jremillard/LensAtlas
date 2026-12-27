"""US10073240B2/embodiment-6: miniature camera lens, 3 elements, 1.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.366559876, 1.674, (1.661, 20.4)),  # 1
    (0.810210192, 0.682, None),
    (0.0, -0.008, None),  # 3: stop
    (7.991638037, 1.343, (1.565, 58)),
    (-3.884654419, 0.229, None),  # 5
    (1.249109886, 0.744, (1.565, 58)),
    (-3.535678572, 0.15, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.868, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.4327687, -2.929789e-03, 6.071908e-03, -2.27461e-03, 3.539614e-04),
    2: (-4.059954, 1.040482e+00, -1.204258e+00, 2.468447e+00, -6.920383e-01),
    4: (41.07085, -8.775183e-02, -2.895657e-01, 1.293403e+00, -2.743432e+00),
    5: (11.00291, -5.0493e-01, 5.164703e-01, -3.620101e-01, 1.044616e-01),
    6: (-6.669279, -5.025961e-02, 2.752122e-02, -4.11927e-03, 4.376235e-04),
    7: (-45.34956, -8.000597e-03, -1.435143e-03, 9.455834e-03, -8.070026e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
