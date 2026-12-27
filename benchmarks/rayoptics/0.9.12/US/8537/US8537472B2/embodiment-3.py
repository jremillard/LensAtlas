"""US8537472B2/embodiment-3: miniature camera lens, 5 elements, 4.25 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.25 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.3055, 0.426, (1.544, 55.9)),  # 1
    (237.7168, 0.113, None),
    (0.0, 1.02, None),  # 3: stop
    (-3238.6956, 0.26, (1.64, 23.3)),
    (3.5164, 0.081, None),  # 5
    (1.93257, 0.588, (1.544, 55.9)),
    (3.5274, 0.4, None),
    (-4.2713, 1.064, (1.544, 55.9)),
    (-1.00267, 0.07, None),
    (9.6194, 0.877, (1.535, 56.3)),  # 10
    (1.05845, 0.8, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (5.49458, -3.73796e-02, -1.49164e-02, -1.50877e-02, 5.05363e-03, -8.14872e-03, 1.27466e-03),
    2: (-1.0, -2.37124e-02, -2.18882e-02, 2.90431e-03, 1.58654e-02, -5.00459e-02, 3.07758e-02),
    4: (-1.0, 1.32076e-02, -5.06113e-02, -1.6149e-02, 4.2071e-02, -2.80265e-02, 5.95734e-03),
    5: (-9.39308, -2.98142e-03, -2.461e-02, 1.27953e-02, -9.10444e-03, 2.65229e-03, -2.00716e-04),
    6: (-4.96512, -2.90143e-02, -5.2231e-03, 1.78209e-02, -1.28825e-02, 3.07166e-03, -1.90188e-04),
    7: (-0.0672872, -2.60367e-02, -2.22665e-02, 1.29421e-02, -3.42704e-03, 1.40624e-04, 0.0),
    8: (4.60812, 2.1736e-02, 1.07287e-02, -2.06522e-02, 1.47884e-02, -4.22066e-03, 4.59782e-04),
    9: (-3.15531, -6.46329e-02, 2.63001e-02, -1.06903e-02, 3.62397e-03, -3.49827e-04, 1.40701e-05),
    10: (-1.0, -2.5951e-02, -8.20031e-03, 4.79819e-03, -7.45511e-04, -1.55784e-04, 3.60703e-05),
    11: (-5.29573, -3.16082e-02, 7.31632e-03, -1.46459e-03, 1.32358e-04, -5.33084e-06, -4.93104e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
