"""US8917458B2/embodiment-3: miniature camera lens, 5 elements, 3.41 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.41 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.206, None),  # 1: stop
    (1.76711, 0.497, (1.544, 55.9)),
    (16.1276, 0.186, None),
    (4.7982, 0.255, (1.64, 23.3)),
    (1.995, 0.194, None),  # 5
    (2.64326, 0.266, (1.64, 23.3)),
    (1.78809, 0.095, None),
    (2.85169, 1.546, (1.535, 56.3)),
    (-0.86842, 0.236, None),
    (-4.7569, 0.285, (1.535, 56.3)),  # 10
    (0.91108, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.207, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.99146, 2.07463e-01, -1.95226e-01, 2.04221e-01, -1.31534e-01, 3.40733e-02, -2.44759e-02),
    3: (-1.0, -2.90378e-02, -7.05418e-03, -4.38447e-02, 6.4738e-02, -8.40712e-02, 1.78456e-03),
    4: (-1.0, -1.28987e-01, -7.93644e-02, 2.62577e-01, -6.9641e-01, 8.26478e-01, -3.8975e-01),
    5: (-3.52967, -5.30984e-02, -7.24302e-02, 1.91323e-01, -4.24136e-01, 3.70307e-01, -1.45054e-01),
    6: (1.96164, -1.98194e-01, -4.86147e-02, 3.02218e-01, -4.16169e-01, 1.51188e-01, -1.12642e-02),
    7: (-7.45875, -1.03896e-01, -5.98577e-02, 1.1641e-01, -7.51796e-02, 4.55399e-02, -9.59723e-03),
    8: (-0.766386, -6.45247e-02, 3.76553e-02, -2.10023e-01, 3.0725e-01, -1.695e-01, 3.27831e-02),
    9: (-4.61622, -1.04995e-01, 1.2607e-01, -1.29933e-01, 6.59514e-02, -1.67417e-02, 1.50576e-03),
    10: (0.904069, -6.95815e-02, -5.68426e-02, 2.77408e-02, -1.08167e-02, -1.92143e-03, 1.87551e-03),
    11: (-6.69453, -9.24872e-02, 3.13517e-02, -1.12843e-02, 2.04843e-03, -1.6744e-04, 1.61338e-05),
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
