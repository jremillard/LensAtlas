"""US10782505B2/embodiment-5: miniature camera lens, 6 elements, 6.11 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.11 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.59, None),  # 1: stop
    (2.001, 0.176, (1.545, 56)),
    (1.852, 0.019, None),
    (1.656, 1.102, (1.545, 56)),
    (-12.629, 0.207, None),  # 5
    (105.753, 0.216, (1.688, 18.7)),
    (3.257, 0.611, None),
    (18.407, 0.232, (1.544, 56)),
    (3.735, 0.712, None),
    (-10.203, 0.495, (1.688, 18.7)),  # 10
    (-3.871, 0.924, None),
    (-3.126, 0.301, (1.534, 55.9)),
    (-26.637, 0.278, None),
    (0.0, 0.102, (1.517, 64.2)),
    (0.0, 0.416, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.34755, -1.9752e-03, 4.3369e-03, 1.2596e-03, 3.4002e-04, -6.9981e-04, 0.0, 0.0),
    3: (-0.18281, 1.0401e-02, -4.0659e-02, 4.7444e-02, -1.8086e-02, 1.4057e-03, 0.0, 0.0),
    4: (0.010323, 1.2072e-02, -4.5312e-02, 3.8229e-02, -1.3155e-02, 1.8481e-04, 3.3685e-04, 0.0),
    5: (-90.0, -1.6784e-02, 1.5765e-02, 2.7856e-03, -7.7414e-03, 2.4432e-03, 6.9461e-05, 0.0),
    6: (-65.735, -1.1005e-01, 2.5024e-01, -1.564e-01, 1.8075e-02, 1.9089e-02, -5.472e-03, 0.0),
    7: (-35.792, 3.1402e-02, 1.2039e-01, 7.6367e-02, -1.6332e-01, 8.3971e-02, 0.0, 0.0),
    8: (2.2728, -1.1651e-01, 2.6839e-01, -1.6116e-01, 3.01e-02, 1.1755e-02, -5.3477e-03, 0.0),
    9: (-30.531, -1.6991e-02, 1.5787e-01, -6.5293e-02, -3.0079e-02, 3.8093e-02, -1.1115e-02, 0.0),
    10: (38.81, -6.1389e-02, -3.2044e-02, 2.7393e-02, -2.4002e-02, 5.2993e-03, -1.3836e-03, 0.0),
    11: (4.3885, -3.2645e-02, -2.0953e-02, 1.5463e-02, -8.652e-03, 1.3712e-03, -1.2212e-04, 0.0),
    12: (-8.0952, -1.2019e-01, 3.3627e-02, 6.6521e-03, -9.7286e-03, 3.518e-03, -5.2513e-04, 2.6258e-05),
    13: (-26.636, -1.1438e-01, 3.7021e-02, -7.4968e-03, -1.2315e-04, 3.7273e-04, -7.833e-05, 5.8744e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
