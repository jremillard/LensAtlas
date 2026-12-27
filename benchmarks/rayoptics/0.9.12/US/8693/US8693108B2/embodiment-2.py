"""US8693108B2/embodiment-2: miniature camera lens, 5 elements, 2.92 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.92 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.136, None),  # 1: stop
    (1.471, 0.484, (1.544, 55.9)),
    (35.356, 0.285, None),
    (-1.425, 0.23, (1.64, 23.3)),
    (-4.624, 0.071, None),  # 5
    (2.655, 0.321, (1.544, 55.9)),
    (-9.444, 0.3, None),
    (-1.133, 0.45, (1.544, 55.9)),
    (-0.634, 0.05, None),
    (1.796, 0.342, (1.535, 56.3)),  # 10
    (0.609, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.642, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.4795, 1.3954e-02, 2.2496e-01, -1.527e+00, 3.6974e+00, -4.6201e+00, 1.3267e+00),
    3: (-1.0, -1.1108e-01, -3.404e-01, 5.3692e-01, -1.7508e+00, 2.1962e+00, -1.1185e+00),
    4: (-1.0367, 2.2347e-02, -3.1267e-01, 2.9925e-01, 9.7336e-02, 7.3122e-01, -7.7139e-01),
    5: (11.107, -1.2983e-01, 4.8557e-01, -5.6711e-01, -3.1607e-01, 1.7481e+00, -1.2315e+00),
    6: (-37.237, -1.9839e-01, 4.8043e-01, -1.8548e+00, 4.4602e+00, -7.1276e+00, 4.1872e+00),
    7: (-19.907, -1.2848e-01, -3.6178e-01, 1.2863e+00, -1.8517e+00, 8.8016e-01, 6.6497e-02),
    8: (-1.055, -4.7791e-03, -3.9352e-01, 5.1041e-01, 9.5223e-01, -1.4846e+00, 5.2086e-01),
    9: (-3.8373, -3.801e-01, 5.6431e-01, -9.592e-01, 1.3929e+00, -9.0378e-01, 2.0452e-01),
    10: (-13.665, -1.5953e-01, -1.6503e-02, 9.1567e-02, -8.5623e-02, 3.2391e-02, -4.3934e-03),
    11: (-5.0963, -1.8372e-01, 1.2977e-01, -8.3267e-02, 3.2467e-02, -7.1878e-03, 6.6487e-04),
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
