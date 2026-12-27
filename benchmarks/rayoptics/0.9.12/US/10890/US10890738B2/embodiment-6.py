"""US10890738B2/embodiment-6: miniature camera lens, 5 elements, 7.48 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.48 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.706, None),  # 1: stop
    (1.73, 0.959, (1.545, 56)),
    (11.226, 0.03, None),
    (11.406, 0.235, (1.66, 20.4)),
    (3.966, 0.373, None),  # 5
    (0.0, 0.289, None),
    (-17.499, 0.401, (1.584, 28.2)),
    (13.718, 1.295, None),
    (-6.2, 0.488, (1.66, 20.4)),
    (-3.485, 0.167, None),  # 10
    (-5.043, 0.33, (1.544, 56)),
    (17.36, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.226, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.18946, 2.7122e-03, 5.7601e-03, -5.3947e-03, 3.5918e-03, -9.2467e-04, 0.0, 0.0),
    3: (0.0, 1.5534e-03, 1.7047e-02, -7.434e-03, -2.1727e-03, 1.0657e-03, 0.0, 0.0),
    4: (0.0, 4.4102e-02, 1.3459e-02, 1.9672e-03, -3.4541e-03, 8.21e-04, 0.0, 0.0),
    5: (-6.5507, 9.2054e-02, -3.6892e-03, 6.958e-02, -5.8779e-02, 3.6689e-02, 0.0, 0.0),
    7: (0.0, 3.8356e-02, 2.4988e-02, -3.9133e-02, 6.3302e-02, -3.8393e-02, 8.8091e-03, 0.0),
    8: (77.913, 4.9798e-02, 1.4811e-02, -1.2797e-02, 2.3884e-02, -1.106e-02, 1.7973e-03, 0.0),
    9: (0.0, 1.4631e-02, -6.3985e-02, 6.1533e-02, -3.8073e-02, 1.1131e-02, -1.1329e-03, 0.0),
    10: (-3.0071, 4.6956e-02, -1.1549e-01, 9.7429e-02, -4.7672e-02, 1.2657e-02, -1.6561e-03, 8.6087e-05),
    11: (0.0, -5.1463e-02, -5.0542e-02, 6.348e-02, -2.8828e-02, 6.627e-03, -7.3598e-04, 3.0125e-05),
    12: (0.0, -1.0223e-01, 4.0873e-02, -1.2739e-02, 2.9808e-03, -4.8214e-04, 3.5411e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
