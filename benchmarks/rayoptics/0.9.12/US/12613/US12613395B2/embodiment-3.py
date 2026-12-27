"""US12613395B2/embodiment-3: wide-angle lens, 7 elements, 1.77 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.77 / 1.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.9588, 0.7, (1.806, 40.7)),  # 1
    (3.0407, 3.6, None),
    (40.0821, 0.7, (1.693, 53.2)),
    (4.4819, 1.527, None),
    (6.7687, 2.065, (1.821, 24.1)),  # 5
    (0.0, 0.665, None),
    (0.0, 0.203, None),  # 7: stop
    (-28.0476, 2.037, (1.619, 63.9)),
    (-6.5712, 0.1, None),
    (5.388, 5.0, (1.619, 63.9)),  # 10
    (-1.4333, 0.005, (1.55, 43.9)),
    (-1.2862, 1.711, (1.821, 24.1)),
    (-3.2891, 0.502, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 1.9, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.00631, 7.06393e-04, -4.02987e-05, 1.12481e-06, -1.41897e-08, 7.17527e-11),
    2: (-1.29457, -2.09449e-04, 2.03316e-04, -2.52074e-05, 1.07737e-06, -8.47552e-09),
    3: (39.0819, -4.93691e-04, 2.89405e-04, -4.9534e-05, 2.81433e-06, -5.29771e-08),
    4: (0.0800711, 1.07149e-02, -1.06544e-03, 8.55361e-04, -1.834e-04, 1.11169e-05),
    5: (2.28248, 6.00305e-03, 2.17414e-04, 3.3245e-05, -9.59681e-06, -4.74206e-07),
    6: (0.0, 1.26549e-02, 8.34904e-04, 1.89381e-04, 4.91127e-05, -2.73829e-05),
    8: (-99.0, 1.32964e-02, 3.39468e-04, -1.01824e-04, 8.83683e-06, -6.85641e-07),
    9: (-2.86842, 5.78122e-04, 2.22485e-04, -3.21938e-05, 4.25308e-06, 9.05699e-07),
    10: (-0.546009, -6.6424e-04, 2.12001e-04, -5.66431e-05, 8.20651e-06, -4.65049e-07),
    11: (-0.927552, -8.98583e-02, 3.39579e-02, -5.71415e-03, 4.91001e-04, -1.70026e-05),
    12: (-0.952054, -3.1125e-02, 1.11076e-02, -1.63165e-03, 1.30048e-04, -4.2953e-06),
    13: (-3.55332, -3.58892e-03, 1.03849e-03, -9.82198e-05, 5.60456e-06, -1.33233e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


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
