"""US12468121B2/embodiment-9: wide-angle lens, 6 elements, 2.87 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.87 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.117, None),  # 1: stop
    (1.9146, 0.339, (1.545, 56.1)),
    (3.974, 0.001, None),
    (0.0, 0.177, None),
    (2.3282, 0.194, (1.566, 37.4)),  # 5
    (1.8931, 0.1, None),
    (0.0, 0.046, None),
    (12.0412, 0.639, (1.544, 56)),
    (-1.7493, 0.248, None),
    (-0.6368, 0.266, (1.686, 18.4)),  # 10
    (-1.0666, -0.351, None),
    (0.0, 0.381, None),
    (1.3546, 0.474, (1.544, 56)),
    (5.6325, 0.205, None),
    (1.0205, 0.294, (1.544, 56)),  # 15
    (0.7132, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.337, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-2.70479, 2.8330009e-02, -8.69053029e-02, 2.31297586e-01, -4.08857675e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-5.20212, -1.60416803e-01, -4.24391246e-03, -9.67394213e-02, -1.99878436e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-61.4436, 5.77263545e-02, -1.42014575e+00, 2.60770146e+00, -3.04620581e+00, 1.41107406e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-24.5991, 1.02510324e-01, -6.56117833e-01, 8.31805554e-01, -3.97546424e-01, -2.86332925e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-9.23704, -5.74000233e-02, 1.98093384e-01, -3.6718923e-01, 2.81369952e-01, -1.06144875e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.41603, -8.89746396e-02, -1.84345244e-01, 1.24310932e-01, 8.30839509e-01, -1.52712845e+00, 9.87529503e-01, -2.17261928e-01, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 8.43699639e-01, -2.75086081e+00, 6.89541654e+00, -1.24635416e+01, 1.98458132e+01, -2.63268422e+01, 2.50264761e+01, -1.52449497e+01, 5.28367075e+00, -7.92714321e-01, 0.0),
    11: (-1.22387, 1.41976743e-01, -5.58737073e-01, 1.16140941e+00, -1.13531034e+00, 6.46184503e-01, -2.04783429e-01, 2.72084532e-02, 0.0, 0.0, 0.0, 0.0),
    13: (-7.48926, 4.85594908e-02, -1.96179072e-02, -6.59156247e-02, 6.28569378e-02, -3.05122115e-02, 8.71249786e-03, -1.31398895e-03, 7.92807257e-05, 0.0, 0.0, 0.0),
    14: (1.29522, 2.22399183e-01, -2.33366908e-01, 1.16918947e-01, -3.90171083e-02, 9.5778933e-03, -1.46718595e-03, 3.51204029e-05, 2.27391285e-05, -2.16355883e-06, 0.0, 0.0),
    15: (-3.43028, -3.59924077e-01, 2.57199339e-01, -1.20566272e-01, 4.09577335e-02, -7.67648561e-03, 5.63864838e-05, 2.35634155e-04, -2.96543892e-05, -1.09547005e-06, 4.19190869e-07, -2.13399094e-08),
    16: (-2.86055, -2.92456055e-01, 2.53092064e-01, -1.66418846e-01, 8.24668439e-02, -3.00836423e-02, 7.89051599e-03, -1.4513483e-03, 1.81321896e-04, -1.46159018e-05, 6.86042932e-07, -1.42781898e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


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
