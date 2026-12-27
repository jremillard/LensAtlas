"""US8675289B2/embodiment-2: miniature camera lens, 5 elements, 2.93 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.93 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.119, None),  # 1: stop
    (1.45411, 0.416, (1.544, 55.9)),
    (14.9042, 0.166, None),
    (-68.9655, 0.26, (1.634, 23.8)),
    (2.14146, 0.106, None),  # 5
    (9.2444, 0.475, (1.544, 55.9)),
    (-1.35702, 0.343, None),
    (-0.63001, 0.28, (1.544, 55.9)),
    (-0.69947, 0.173, None),
    (2.15512, 0.58, (1.535, 56.3)),  # 10
    (0.92794, 0.5, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.119189, 2.838e-03, 5.88342e-02, -2.70836e-01, 6.94897e-01, -1.68947e+00, 8.21146e-02, 0.0),
    3: (-1.0, -1.3663e-01, -4.28918e-02, -1.20364e-01, -7.60301e-01, -1.06898e+00, -1.29541e-01, 0.0),
    4: (-1.0, -5.71493e-01, 6.66416e-01, -1.63486e+00, 5.35974e-01, -1.21658e+00, 7.48578e-02, 0.0),
    5: (-26.2139, -2.44833e-01, 3.84414e-01, -5.83511e-01, 3.01572e-03, -5.19946e-04, 5.49395e-02, 0.0),
    6: (3.0, -2.3653e-01, 8.1581e-02, 6.25944e-01, -4.22372e-01, -1.68576e+00, 2.97235e+00, -1.60448e+00),
    7: (0.939146, 1.70485e-02, -3.59319e-02, 1.11889e-01, 6.88362e-01, -4.63342e-01, 7.36339e-02, 0.0),
    8: (-2.19612, 8.75181e-02, -7.21832e-01, 1.45522e+00, -1.1634e+00, 8.50274e-02, 4.3141e-01, -3.23651e-01),
    9: (-0.75558, 4.89289e-01, -3.66471e-01, 1.23096e-01, 2.23102e-01, -1.08355e-01, -1.46008e-01, 1.09012e-01),
    10: (-30.0, -2.47389e-01, 6.51623e-02, -4.38007e-02, 1.20796e-02, 2.56258e-03, -1.23052e-03, 8.02072e-04),
    11: (-6.82458, -1.20002e-01, 5.0155e-02, -2.24373e-02, 5.66814e-03, -8.55173e-04, 7.07758e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
