"""US9001435B2/embodiment-3: miniature camera lens, 5 elements, 3.82 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.82 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.333, None),  # 1: stop
    (1.453, 0.615, (1.575, 56.5)),
    (-37.411, 0.045, None),
    (-147.723, 0.22, (1.634, 23.8)),
    (3.173, 0.471, None),  # 5
    (-5.997, 0.342, (1.607, 26.6)),
    (-7.276, 0.445, None),
    (-1405.752, 0.333, (1.634, 23.8)),
    (22.835, 0.1, None),
    (2.1, 0.986, (1.544, 55.9)),  # 10
    (1.631, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.231, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.21698, -2.6574e-02, 1.3005e-01, -3.702e-01, 5.4238e-01, -3.9345e-01, 1.0125e-01, 0.0),
    3: (-1.0, 4.3508e-02, -2.6842e-01, 1.1627e+00, -2.2726e+00, 2.0129e+00, -6.5508e-01, 0.0),
    4: (5.0, -1.1632e-02, -6.1288e-02, 7.5249e-01, -1.8497e+00, 1.8864e+00, -6.5142e-01, 0.0),
    5: (-7.9533, -6.1256e-03, 1.0753e-01, -9.4766e-02, 6.2074e-02, -1.3675e-01, 2.7117e-01, 0.0),
    6: (-29.328, -1.7811e-01, -2.8881e-01, -1.3079e-01, 3.1629e+00, -8.7112e+00, 1.0096e+01, -4.1663e+00),
    7: (-21.689, -1.2314e-01, -6.5455e-02, -8.4805e-01, 3.0613e+00, -4.5319e+00, 3.2924e+00, -9.1625e-01),
    8: (-0.99903, 4.0718e-01, -8.0784e-01, 8.4035e-01, -6.2637e-01, 2.6984e-01, -5.4462e-02, 3.4251e-03),
    9: (-11.416, 1.84e-01, -2.4507e-01, 1.3447e-01, -5.9169e-02, 2.0717e-02, -4.144e-03, 3.2581e-04),
    10: (-1.9475, -3.7821e-01, 2.5533e-01, -1.015e-01, 2.6053e-02, -4.1773e-03, 3.7687e-04, -1.4543e-05),
    11: (-3.7621, -1.8405e-01, 1.1055e-01, -5.4529e-02, 1.7585e-02, -3.3631e-03, 3.4204e-04, -1.4157e-05),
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
