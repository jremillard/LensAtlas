"""US9335514B2/embodiment-8: wide-angle lens, 5 elements, 2.13 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.13 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.152, 0.747, (1.53, 55.8)),  # 1
    (2.653, 0.853, None),
    (0.0, 0.024, None),  # 3: stop
    (12.209, 0.812, (1.542, 62.9)),
    (-1.358, 0.113, None),  # 5
    (0.0, 0.373, (1.633, 23.4)),
    (2.673, 0.094, None),
    (22.759, 1.379, (1.544, 55.9)),
    (-1.059, 0.056, None),
    (1.848, 0.523, (1.65, 21.4)),  # 10
    (0.852, 0.747, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.443, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 9.6515e-02, -3.3057e-02, 1.1219e-02, 1.7447e-03, -2.9113e-03, 1.0459e-03, -1.281e-04),
    2: (-3.4864, 2.0794e-01, 2.7384e-01, -1.4005e+00, 4.0737e+00, -6.2754e+00, 5.1712e+00, -1.7361e+00),
    4: (-78.691, -9.571e-02, 2.7733e-01, -4.432e+00, 2.4131e+01, -7.5455e+01, 1.2286e+02, -8.5793e+01),
    5: (-6.1698, -4.254e-01, 8.3331e-01, -3.8509e+00, 1.1032e+01, -1.8843e+01, 1.7175e+01, -6.6273e+00),
    6: (0.0, -2.0893e-01, 3.2545e-01, -1.5008e+00, 3.6232e+00, -4.8014e+00, 3.3791e+00, -9.9242e-01),
    7: (0.59085, -9.9844e-02, -8.3294e-02, 9.4541e-02, -1.2817e-02, -1.1131e-02, 2.4957e-03, -5.8039e-04),
    8: (-78.266, 7.9604e-02, -1.6983e-01, 6.5276e-02, 1.6085e-01, -1.8826e-01, 7.8561e-02, -1.1954e-02),
    9: (-5.4012, -3.2046e-01, 4.5017e-01, -4.7585e-01, 3.1417e-01, -1.1008e-01, 1.6329e-02, -1.3265e-04),
    10: (-6.1078, -1.7205e-01, 7.8709e-02, -6.0236e-02, 3.6974e-02, -1.023e-02, -5.2082e-05, 3.2718e-04),
    11: (-3.4586, -1.3659e-01, 6.8729e-02, -3.0326e-02, 1.1202e-02, -2.9506e-03, 4.426e-04, -2.7624e-05),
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
