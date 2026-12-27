"""US10073251B2/embodiment-2: miniature camera lens, 6 elements, 3.87 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.87 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.111, 0.595, (1.545, 56)),  # 1
    (-100.0, 0.032, None),
    (21.622, 0.23, (1.671, 19.5)),
    (6.368, 0.072, None),
    (0.0, 0.536, None),  # 5: stop
    (5.378, 0.245, (1.671, 19.5)),
    (3.749, 0.24, None),
    (-5.88, 0.666, (1.544, 55.9)),
    (-4.838, 0.048, None),
    (1.424, 0.32, (1.544, 55.9)),  # 10
    (2.543, 0.633, None),
    (2.322, 0.374, (1.544, 55.9)),
    (1.146, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.331, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.43171, -1.0347e-02, 2.6489e-02, -7.7821e-02, 8.9421e-02, -5.3821e-02, 1.1429e-02, 0.0),
    2: (82.259, -1.9239e-01, 4.4518e-01, -5.4981e-01, 3.7294e-01, -1.3619e-01, 2.0821e-02, 0.0),
    3: (90.0, -2.3892e-01, 5.4012e-01, -6.6101e-01, 4.4087e-01, -1.4274e-01, 1.6434e-02, 0.0),
    4: (-11.389, -1.1218e-01, 1.8302e-01, -2.4028e-01, 1.6227e-01, -4.2203e-02, 0.0, 0.0),
    6: (6.813, -1.9182e-01, -7.8786e-03, -2.2833e-02, 4.4627e-02, 0.0, 0.0, 0.0),
    7: (0.51771, -1.3551e-01, -1.647e-02, -2.2735e-02, 5.5756e-02, -1.3457e-02, 0.0, 0.0),
    8: (-58.196, -2.8944e-03, 3.7588e-02, -1.7723e-01, 1.585e-01, -4.1842e-02, 0.0, 0.0),
    9: (8.0948, -2.622e-01, 2.5516e-01, -1.7212e-01, 5.8397e-02, -5.5092e-04, -2.3218e-03, 0.0),
    10: (-6.3804, 1.4704e-01, -2.247e-01, 1.0122e-01, -2.6783e-02, 4.4235e-03, -3.2867e-04, 0.0),
    11: (-0.7186, 2.507e-01, -4.0515e-01, 2.6096e-01, -1.018e-01, 2.4075e-02, -3.1218e-03, 1.6861e-04),
    12: (0.0, -4.0021e-01, 1.8236e-01, -5.0558e-02, 9.328e-03, -1.2252e-03, 1.069e-04, -5.1665e-06),
    13: (-3.872, -2.2868e-01, 1.4095e-01, -6.6651e-02, 2.0528e-02, -3.6859e-03, 3.4626e-04, -1.3116e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
