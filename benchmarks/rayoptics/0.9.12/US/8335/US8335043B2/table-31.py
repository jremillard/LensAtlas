"""US8335043B2/table-31: miniature camera lens, 6 elements, 6.07 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.07 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.970101, 1.154, (1.514, 56.8)),  # 1
    (1.650737, 0.762, None),
    (5.776628, 0.705, (1.65, 21.4)),
    (4.853227, 0.465, None),
    (-7.539413, 0.83, (1.633, 23.4)),  # 5
    (-9.463071, 0.07, None),
    (0.0, 0.07, None),  # 7: stop
    (3.549702, 1.542, (1.589, 61.3)),
    (-1.836718, 0.103, None),
    (-3.57173, 0.655, (1.583, 30.2)),  # 10
    (4.832072, 0.969, None),
    (3.819151, 0.676, (1.633, 23.4)),
    (2.843128, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.4, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.85087, 4.4375e-02, -1.19555e-02, 1.38513e-03, -5.63082e-05),
    2: (-2.29558, 4.16058e-02, -1.37225e-02, 4.64149e-03, -3.94447e-04),
    3: (-22.1336, 3.341e-02, -2.74508e-04, -7.78169e-04, -6.78565e-04),
    4: (-24.4387, 5.97019e-02, -8.02247e-04, -6.25356e-03, -9.86034e-04),
    5: (28.825, 3.94031e-02, 6.52764e-04, 3.19406e-03, 6.31442e-04),
    6: (-68.4598, 5.10779e-03, 1.68297e-02, -1.32994e-02, 1.38554e-02),
    10: (4.47433, -7.5932e-02, 8.15169e-03, -3.66452e-03, 8.27408e-04),
    11: (-65.305, -2.66544e-02, -4.3141e-03, 3.56665e-04, 2.01183e-05),
    12: (-89.2702, -4.04839e-02, 1.56362e-02, -3.10768e-03, 1.50119e-04),
    13: (-65.9334, -7.87314e-02, 2.03421e-02, -2.71644e-03, 1.94522e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
