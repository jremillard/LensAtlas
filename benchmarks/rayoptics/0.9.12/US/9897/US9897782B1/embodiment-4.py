"""US9897782B1/embodiment-4: wide-angle lens, 6 elements, 1.928 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 6
EPD = 1.928 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (3.572, 0.974, (1.535, 56)),
    (1.135, 1.43, None),
    (11.783, 1.393, (1.635, 23.9)),
    (-20.305, 0.25, None),  # 5
    (0.0, 0.049, None),  # 6: stop
    (2.058, 0.952, (1.535, 56)),
    (-1.699, 0.048, None),
    (-8.911, 0.487, (1.635, 23.9)),
    (1.722, 0.11, None),  # 10
    (3.216, 1.251, (1.535, 56)),
    (-1.809, 0.152, None),
    (6.854, 0.919, (1.635, 23.9)),
    (1.775, 0.619, None),
    (0.0, 0.21, (1.517, 64.167)),  # 15
    (0.0, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-4.0343, 2.571e-03, 2.8423e-04, 1.8453e-06, 4.5036e-07),
    3: (-0.79764, 5.4783e-03, 6.685e-03, 5.8629e-04, 2.5877e-04),
    4: (-91.353, -2.412e-02, -9.3332e-03, 4.4933e-03, -3.1846e-04),
    5: (193.59, -8.009e-02, 4.8411e-02, -1.0213e-02, 2.1887e-03),
    7: (-5.9527, -1.1428e-02, 1.0645e-02, -4.701e-02, 2.4701e-03),
    8: (0.45848, 5.3098e-02, -6.6241e-02, 1.5815e-02, 1.5983e-03),
    9: (58.894, -1.1801e-01, 9.57e-02, -1.0347e-01, 6.0192e-02),
    10: (-9.413, 1.9848e-02, 4.7669e-03, -1.6044e-03, 3.5338e-04),
    11: (-0.80747, -6.3097e-03, 1.1516e-02, -2.6958e-03, 6.7575e-04),
    12: (-2.813, 1.3167e-02, -6.6287e-04, -8.2881e-03, 4.1668e-03),
    13: (-94.808, -4.4008e-02, -1.6133e-02, 3.6841e-03, -1.6409e-03),
    14: (-6.3851, -3.9461e-02, 4.8178e-03, -8.6117e-04, 4.5404e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
