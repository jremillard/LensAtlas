"""US8736979B2/embodiment-10: miniature camera lens, 7 elements, 3.41 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.41 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.8829, 0.257, (1.544, 55.9)),  # 1
    (3.0583, 0.08, None),
    (2.22264, 0.378, (1.544, 55.9)),
    (5.9527, 0.038, None),
    (0.0, 0.163, None),  # 5: stop
    (1.8548, 0.24, (1.634, 23.8)),
    (1.84992, 0.218, None),
    (11.2916, 0.812, (1.544, 55.9)),
    (-2.03011, 0.229, None),
    (-0.77383, 0.366, (1.634, 23.8)),  # 10
    (-1.43124, 0.03, None),
    (3.4981, 0.738, (1.53, 55.8)),
    (-1.24773, 0.11, None),
    (20.9252, 0.533, (1.53, 55.8)),
    (0.96413, 0.7, None),  # 15
    (0.0, 0.15, (1.516, 64.1)),
    (0.0, 0.525, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.5795, -1.15879e-02, -1.15791e-03, 8.36407e-03, 1.03746e-02, -3.15757e-03, 0.0),
    2: (-11.8187, -2.48454e-02, 3.5125e-02, -3.48093e-02, 9.6886e-02, -7.51579e-08, 0.0),
    3: (-5.83058, -1.87504e-02, 1.55456e-01, -3.6265e-01, 2.92472e-01, 3.32816e-01, -4.27632e-01),
    4: (-20.0, -9.59097e-02, 2.99677e-02, 8.7318e-02, -2.55241e-01, 1.09875e-01, -4.04522e-02),
    6: (-5.95059, -1.7535e-01, 1.56379e-01, -3.93096e-01, 2.68545e-01, 2.35814e-03, -2.26124e-01),
    7: (-2.85888, -1.64415e-01, 8.82861e-02, -1.15832e-01, 4.99876e-02, -2.0357e-02, -5.77218e-03),
    8: (-7.5258, -4.51427e-02, -1.29082e-02, 3.55455e-02, -2.82721e-02, -1.7558e-02, 1.71898e-02),
    9: (0.398278, -3.5497e-02, -4.3476e-02, 9.87332e-03, -3.04876e-03, 3.84665e-03, 1.28611e-03),
    10: (-1.46248, 2.25983e-01, -3.80811e-01, 3.61099e-01, -2.09491e-01, 9.72259e-02, -2.35294e-02),
    11: (-1.78164, 8.44047e-02, -1.14822e-01, 1.05642e-01, -5.63719e-02, 2.07897e-02, -3.54294e-03),
    12: (-2.12199, -1.03624e-01, 6.88251e-02, -2.58817e-02, 3.94339e-03, -3.72738e-04, 2.60813e-05),
    13: (-6.66059, 1.59413e-02, -1.36101e-02, 3.25223e-02, -1.90465e-02, 4.36017e-03, -3.5323e-04),
    14: (-1.0, -8.44815e-02, 1.98136e-02, -2.04402e-03, 1.55735e-04, 3.26989e-05, -7.3017e-06),
    15: (-5.48675, -4.4667e-02, 1.11491e-02, -2.16933e-03, 2.2748e-04, -1.19224e-05, 2.42933e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
