"""US11385442B2/embodiment-5: miniature camera lens, 7 elements, 3.43 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.43 / 1.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.779, 0.34, (1.583, 30.2)),  # 1
    (-7.8, 0.057, None),
    (2.32, 0.243, (1.544, 55.9)),
    (2.18, 0.099, None),
    (1.679, 0.467, (1.544, 55.9)),  # 5
    (-35.284, -0.02, None),
    (0.0, 0.07, None),  # 7: stop
    (3.941, 0.255, (1.671, 19.5)),
    (2.752, 0.695, None),
    (4.347, 0.22, (1.671, 19.5)),  # 10
    (2.628, 0.187, None),
    (18.072, 1.129, (1.544, 55.9)),
    (-1.118, 0.31, None),
    (16.886, 0.3, (1.534, 55.9)),
    (0.94, 0.5, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-44.464, -1.2469e-02, 2.6575e-02, -1.3336e-02, 3.5449e-03, -3.4366e-04, 0.0, 0.0),
    2: (-77.623, 5.7187e-03, 4.3263e-02, -3.9427e-02, 2.4102e-02, -9.6315e-03, 2.0545e-03, 0.0),
    3: (-4.6754, -8.0982e-02, 6.7959e-02, -9.1745e-02, 4.0566e-02, -5.1001e-03, 0.0, 0.0),
    4: (-6.8719, -1.9008e-01, 1.1105e-01, -4.7914e-02, 3.4801e-03, 3.0385e-03, 0.0, 0.0),
    5: (-6.9168, 2.4349e-02, -6.8251e-02, 1.0552e-01, -3.8767e-02, -6.0249e-03, 0.0, 0.0),
    6: (-39.691, -1.0053e-01, 1.6279e-01, -1.7288e-01, 1.177e-01, -4.4887e-02, 0.0, 0.0),
    8: (-3.8024, -8.4005e-02, 2.2209e-01, -1.7403e-01, 5.712e-02, 5.8007e-03, -1.1244e-02, 0.0),
    9: (4.2835, -4.1141e-02, 3.6396e-02, 8.1862e-02, -2.0152e-01, 1.769e-01, -6.3541e-02, 0.0),
    10: (-38.583, -1.9398e-01, 1.0133e-01, -6.1996e-02, -2.1429e-02, 5.8689e-02, -2.0708e-02, 0.0),
    11: (-21.011, -9.9299e-02, -2.2673e-02, 9.9235e-02, -1.2628e-01, 9.3645e-02, -3.3429e-02, 4.4341e-03),
    12: (14.223, 6.8418e-04, -4.5086e-02, -5.6163e-03, 4.0304e-02, -2.8999e-02, 9.5709e-03, -1.3093e-03),
    13: (-5.5108, -7.9251e-02, 2.4092e-02, -2.2726e-02, 1.1979e-02, -2.3667e-03, 1.1693e-04, 1.4083e-05),
    14: (41.697, -1.1998e-01, -8.5582e-02, 9.2781e-02, -3.5283e-02, 6.9922e-03, -7.1758e-04, 3.0045e-05),
    15: (-4.4125, -9.9606e-02, 3.4494e-02, -7.2752e-03, 7.2846e-04, -1.1779e-05, -4.2658e-06, 2.8678e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
