"""US9195030B2/embodiment-8: miniature camera lens, 6 elements, 3.55 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.55 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.158, None),  # 1: stop
    (1.545, 0.228, (1.544, 55.9)),
    (1.563, 0.142, None),
    (1.768, 0.511, (1.544, 55.9)),
    (-100.0, 0.188, None),  # 5
    (-4.514, 0.342, (1.544, 55.9)),
    (-1.732, 0.083, None),
    (-1.001, 0.478, (1.639, 23.5)),
    (-2.737, 0.17, None),
    (2.424, 0.506, (1.607, 26.6)),  # 10
    (-16.291, 0.573, None),
    (10.996, 0.381, (1.583, 30.2)),
    (1.593, 0.5, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.329, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.97974, -1.021e-01, -4.692e-02, 3.0832e-01, -7.559e-01, 7.4161e-01, -3.031e-01, 0.0),
    3: (-0.56645, -1.9123e-01, 1.0025e-01, 1.5237e-02, -2.7719e-01, 3.2886e-01, -2.2103e-01, 0.0),
    4: (-6.9743, -2.5447e-02, -1.5606e-03, -5.7169e-01, 1.2499e+00, -1.6522e+00, 7.3139e-01, 0.0),
    5: (90.0, -1.4095e-01, -1.8539e-01, 6.2672e-02, -1.6014e-01, 2.012e-01, -3.3343e-02, 0.0),
    6: (2.4933, -1.8706e-01, 7.9731e-02, -7.1721e-01, 8.1414e-01, 8.1855e-02, -2.333e-01, 0.0),
    7: (-3.2285, -1.3029e-01, 1.311e-01, -4.3165e-01, 6.6072e-01, -4.4904e-01, 1.3461e-01, 0.0),
    8: (-1.4315, 1.3615e-01, -2.3628e-01, 7.0165e-01, -9.0176e-01, 5.4971e-01, -1.2838e-01, 0.0),
    9: (-5.3727, -5.1692e-02, 4.0459e-02, 8.6499e-02, -4.5104e-02, -4.114e-03, 4.4537e-03, 0.0),
    10: (-29.81, 8.2345e-02, -1.8539e-01, 1.9357e-01, -1.4274e-01, 7.3143e-02, -2.2542e-02, 2.8785e-03),
    11: (68.631, 4.6788e-02, 2.1497e-02, -1.0702e-01, 1.0222e-01, -4.5443e-02, 9.8321e-03, -8.3982e-04),
    12: (26.401, -3.0454e-01, 1.7035e-01, -4.4281e-02, -1.1869e-02, 1.2309e-02, -3.1321e-03, 2.6606e-04),
    13: (-7.1445, -1.6403e-01, 8.7454e-02, -2.991e-02, 4.8354e-03, 2.7079e-05, -1.2253e-04, 1.2138e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
