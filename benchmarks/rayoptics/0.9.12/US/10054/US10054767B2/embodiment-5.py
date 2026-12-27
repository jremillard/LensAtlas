"""US10054767B2/embodiment-5: miniature camera lens, 6 elements, 4.707 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.707 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (7.855838957, 0.8, (1.544, 55.96)),
    (-11.61581333, 0.0, None),
    (0.0, 0.075, None),
    (4.260491116, 0.325, (1.584, 29.88)),  # 5
    (3.084627113, 0.494, None),
    (5.359626372, 0.325, (1.642, 22.46)),
    (2.554763888, 0.116, None),
    (2.953547895, 0.845, (1.544, 55.96)),
    (-16.95896892, 0.35, None),  # 10
    (-2.611639694, 1.531, (1.544, 55.96)),
    (-1.388955716, 0.05, None),
    (2.866755728, 0.923, (1.642, 22.46)),
    (1.306378913, 0.906, None),
    (0.0, 0.269, (1.517, 64.13)),  # 15
    (0.0, 1.081, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-77.69008, 1.663951e-02, -9.609908e-03, -2.641415e-03, 6.180458e-03, -4.19643e-03, 1.344448e-03, -1.78789e-04),
    3: (-22.94206, 8.752681e-02, -2.031369e-01, 2.121885e-01, -1.343413e-01, 5.084074e-02, -1.061141e-02, 9.316844e-04),
    5: (-89.98595, 2.281024e-01, -3.856682e-01, 3.526392e-01, -2.012232e-01, 6.888647e-02, -1.272821e-02, 9.332312e-04),
    6: (-52.54363, 2.004239e-01, -2.946639e-01, 2.44579e-01, -1.343813e-01, 4.576307e-02, -8.730773e-03, 7.003246e-04),
    7: (3.012059, -5.819287e-02, 3.723602e-02, -5.766727e-02, 4.241138e-02, -1.802699e-02, 3.947455e-03, -3.328407e-04),
    8: (-1.47434, -9.162777e-02, 6.242696e-02, -5.017373e-02, 2.542794e-02, -7.513155e-03, 1.170586e-03, -7.327687e-05),
    9: (-3.077811, -4.358891e-02, 3.664333e-02, -2.31598e-02, 9.244855e-03, -2.186457e-03, 2.668437e-04, -1.28305e-05),
    10: (-29.97759, -7.214742e-03, 1.250568e-02, -9.337641e-03, 4.117993e-03, -9.68485e-04, 1.116607e-04, -5.119732e-06),
    11: (-1.699552, 1.168022e-02, 5.524252e-03, -7.489727e-03, 4.488701e-03, -1.164451e-03, 1.385786e-04, -6.301366e-06),
    12: (-4.432222, -6.741678e-02, 3.851271e-02, -1.709735e-02, 4.932851e-03, -8.217596e-04, 7.399863e-05, -2.799431e-06),
    13: (-0.5486023, -2.869136e-02, 3.231687e-03, -1.1142e-03, 2.869713e-04, -4.32797e-05, 3.339807e-06, -1.003529e-07),
    14: (-4.576987, 1.491198e-03, -3.675809e-03, 8.906586e-04, -1.214585e-04, 9.503187e-06, -3.956757e-07, 6.852189e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
