"""US8786962B2/embodiment-3: miniature camera lens, 5 elements, 3.71 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.71 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.19, None),  # 1: stop
    (1.63055, 0.56, (1.544, 55.9)),
    (14.0331, 0.249, None),
    (-3.4408, 0.25, (1.64, 23.3)),
    (13.2131, 0.193, None),  # 5
    (3.5898, 0.334, (1.544, 55.9)),
    (-4.9823, 0.467, None),
    (-0.82237, 0.275, (1.64, 23.3)),
    (-0.94633, 0.172, None),
    (2.23044, 0.782, (1.544, 55.9)),  # 10
    (1.48594, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.117813, -7.78884e-03, -5.15337e-03, -1.16683e-01, 2.30406e-01, -2.28241e-01, -2.88318e-02),
    3: (-32.337, -9.58802e-02, 3.539e-02, -2.18448e-01, -6.38196e-02, 2.93819e-01, -1.69545e-01),
    4: (-50.0, -4.0438e-01, 7.05899e-01, -1.27003e+00, 1.26025e+00, -4.62802e-01, 4.03185e-02),
    5: (-1.0, -3.4131e-01, 6.38888e-01, -8.88038e-01, 6.27119e-01, -5.94767e-02, -1.08096e-01),
    6: (-50.0, -2.01871e-01, 1.04822e-01, -1.53514e-01, 1.01972e-01, -1.92765e-01, 7.08013e-02),
    7: (-1.0, -2.00619e-01, 1.80182e-01, -2.55366e-01, 3.45066e-01, -2.76574e-01, 1.03634e-01),
    8: (-1.88659, -1.81232e-01, 1.76064e-01, -5.54239e-02, 1.38352e-01, -9.47342e-02, 1.1051e-02),
    9: (-1.61075, -1.04693e-01, 1.19025e-01, -3.57515e-02, 1.9705e-02, 3.73094e-03, -4.83792e-03),
    10: (-11.2949, -1.26365e-01, 1.50564e-02, 3.99908e-03, -7.31321e-05, -1.56813e-04, 7.66529e-06),
    11: (-4.68888, -1.0254e-01, 3.78592e-02, -1.2214e-02, 2.71373e-03, -3.56499e-04, 2.03009e-05),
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
