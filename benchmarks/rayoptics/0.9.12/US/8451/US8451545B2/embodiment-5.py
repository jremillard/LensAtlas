"""US8451545B2/embodiment-5: miniature camera lens, 5 elements, 4.42 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.42 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.02048, 0.582, (1.535, 56.3)),  # 1
    (-15.3846, 0.102, None),
    (0.0, -0.002, None),  # 3: stop
    (5.6956, 0.25, (1.634, 23.8)),
    (2.41272, 0.583, None),  # 5
    (9.99, 0.462, (1.634, 23.8)),
    (7.4999, 0.466, None),
    (-16.5353, 0.852, (1.535, 56.3)),
    (-0.80983, 0.21, None),
    (-1.58154, 0.282, (1.535, 56.3)),  # 10
    (1.49936, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.719, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.74067, -1.98576e-02, 1.21634e-03, 3.83343e-02, -7.59112e-02, 1.57766e-02, 3.22873e-02),
    2: (-50.0, -4.93972e-02, 1.05901e-01, 1.46884e-01, -3.06051e-01, -4.48936e-01, 8.52567e-01),
    4: (9.98154, -1.97437e-01, 3.43247e-01, -1.66052e-01, -3.66354e-01, 4.29155e-01, -1.13058e-02),
    5: (2.28059, -2.07642e-01, 2.31853e-01, -2.27701e-01, 7.82506e-02, -2.15686e-02, 2.9964e-02),
    6: (-20.0, -8.69032e-02, 5.67844e-04, 4.69084e-02, -4.08987e-02, 1.51424e-02, -4.6046e-03),
    7: (16.9325, -8.08105e-02, 2.16401e-02, -4.65644e-03, 1.14028e-02, -2.90845e-03, 5.57775e-05),
    8: (-22.1184, -7.26724e-02, 2.91603e-02, -1.78301e-02, 1.15181e-03, 1.31575e-03, 2.11885e-04),
    9: (-3.85555, -7.3042e-02, 3.85631e-02, -1.1084e-02, 8.92508e-04, 4.31774e-04, -6.09681e-05),
    10: (-15.0109, -3.56401e-02, 3.39638e-03, 1.76931e-03, -2.08588e-04, 8.51982e-06, -2.28474e-06),
    11: (-14.5461, -4.05237e-02, 5.53437e-03, -8.43406e-04, 2.36937e-05, 5.98748e-06, 2.55234e-07),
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
