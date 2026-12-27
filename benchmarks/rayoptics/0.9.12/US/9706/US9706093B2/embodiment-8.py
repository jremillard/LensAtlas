"""US9706093B2/embodiment-8: miniature camera lens, 7 elements, 4.33 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.33 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.357, None),  # 1: stop
    (1.856, 0.546, (1.56, 56)),
    (11.633, 0.112, None),
    (4.45, 0.245, (1.66, 21)),
    (2.303, 0.419, None),  # 5
    (8.749, 0.542, (1.56, 56)),
    (-444.319, 0.143, None),
    (-46.895, 0.25, (1.6, 32)),
    (17.713, 0.181, None),
    (-2.257, 0.318, (1.56, 56)),  # 10
    (-1.966, 0.05, None),
    (2.738, 0.561, (1.56, 56)),
    (12.313, 0.7, None),
    (-6.361, 0.292, (1.56, 56)),
    (3.115, 0.31, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.368, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.02188, 5.5012e-03, 9.3604e-03, -1.4197e-02, 2.0744e-02, 8.67e-04, -1.4709e-02, 7.8947e-03),
    3: (-30.0, -4.299e-02, 1.2625e-01, -1.6433e-01, 1.1033e-01, 3.113e-02, -8.9067e-02, 3.6512e-02),
    4: (-19.542, -1.0428e-01, 2.4979e-01, -4.1241e-01, 5.5494e-01, -5.195e-01, 2.7578e-01, -6.3529e-02),
    5: (-4.4496, -5.0033e-02, 1.6305e-01, -2.0224e-01, 2.2551e-01, -1.8057e-01, 8.5e-02, -1.5636e-02),
    6: (-1.0, -4.6326e-02, -1.6375e-02, -4.3482e-03, 1.731e-02, -1.9138e-02, -7.9946e-03, 9.7877e-03),
    7: (-30.0, -7.1744e-02, -4.2104e-02, 3.636e-03, -6.4873e-03, 3.2991e-03, 3.8455e-03, -2.0694e-03),
    8: (-30.0, -1.6177e-01, 8.6448e-03, 5.7906e-03, 8.0492e-03, 2.8954e-03, -5.9588e-05, -1.1695e-03),
    9: (-30.0, -1.1249e-01, 3.1544e-02, -4.1788e-02, 5.8318e-02, -4.1849e-02, 1.5951e-02, -2.3502e-03),
    10: (-17.654, 1.7471e-02, -2.7356e-02, 3.4043e-04, 1.7761e-03, 1.2167e-03, 2.3355e-04, -1.95e-04),
    11: (-0.36147, -6.1712e-03, 1.2858e-02, 9.4765e-03, -1.2794e-03, -2.7139e-04, -1.8358e-05, 0.0),
    12: (-30.0, -3.0609e-02, -7.3723e-02, 8.1443e-02, -5.1968e-02, 2.1245e-02, -5.309e-03, 5.8123e-04),
    13: (0.45984, -3.1322e-02, -5.524e-02, 4.1654e-02, -1.8208e-02, 5.0383e-03, -7.9598e-04, 5.4859e-05),
    14: (-26.869, -1.8801e-01, 3.5183e-02, -3.6592e-03, -1.3605e-04, 6.6904e-04, -1.6512e-04, 1.1125e-05),
    15: (-6.5262, -1.4199e-01, 4.9946e-02, -1.3885e-02, 2.5644e-03, -2.4963e-04, 5.3178e-06, 5.191e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
