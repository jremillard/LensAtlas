"""US10185128B2/embodiment-8: miniature camera lens, 5 elements, 3.31 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.31 / 1.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (1.674, 0.61, (1.545, 56)),
    (-18.857, 0.035, None),
    (37.403, 0.21, (1.634, 23.8)),
    (4.709, 0.39, None),  # 5
    (0.0, 0.21, (1.671, 19.3)),
    (6.131, 0.191, None),
    (-3.754, 0.954, (1.544, 55.9)),
    (-0.764, 0.052, None),
    (5.087, 0.499, (1.515, 56.5)),  # 10
    (0.739, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.739, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.1493, 1.2507e-01, -4.634e-02, -3.294e-01, 7.2723e-01, -8.8029e-01, 3.8928e-01, 0.0),
    3: (9.6813, -2.7323e-01, 7.3411e-01, -1.3939e+00, 1.2689e+00, -4.5865e-01, 2.1931e-02, 0.0),
    4: (90.0, -2.3016e-01, 1.1029e+00, -2.0484e+00, 2.2587e+00, -1.1521e+00, 2.8872e-01, 0.0),
    5: (-11.912, -4.9295e-02, 3.3666e-01, -3.7749e-01, -1.3838e-01, 5.6934e-01, -2.9431e-01, 0.0),
    6: (0.0, -5.0335e-01, 9.6785e-02, -2.3602e-01, 2.8013e-01, -7.8069e-01, 5.2171e-01, 0.0),
    7: (-22.054, -3.5474e-01, 2.7322e-02, 5.0307e-02, 2.1805e-01, -3.4668e-01, 1.9379e-01, -1.2742e-02),
    8: (-31.417, -3.9556e-02, -1.8499e-02, -6.4326e-01, 1.7885e+00, -1.8697e+00, 9.0427e-01, -1.7155e-01),
    9: (-3.4377, -1.2936e-01, -1.0129e-01, 3.1903e-01, -4.3718e-01, 3.3443e-01, -1.2108e-01, 1.6188e-02),
    10: (-1.0, -1.8374e-01, -2.2147e-02, 1.0309e-01, -6.7368e-02, 2.1654e-02, -3.5101e-03, 2.2728e-04),
    11: (-4.9567, -1.1981e-01, 5.77e-02, -2.1178e-02, 5.0884e-03, -7.7804e-04, 6.6329e-05, -2.3584e-06),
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
