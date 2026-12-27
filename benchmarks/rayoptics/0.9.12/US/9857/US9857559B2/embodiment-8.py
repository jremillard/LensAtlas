"""US9857559B2/embodiment-8: miniature camera lens, 6 elements, 6.37 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.37 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.514, None),  # 1: stop
    (1.457, 0.716, (1.544, 55.9)),
    (12.474, 0.064, None),
    (14.903, 0.23, (1.64, 23.3)),
    (2.77, 0.11, None),  # 5
    (2.626, 0.364, (1.544, 55.9)),
    (3.993, 0.494, None),
    (-2.426, 0.22, (1.64, 23.3)),
    (-2.627, 0.45, None),
    (2.969, 0.23, (1.544, 55.9)),  # 10
    (1.132, 1.162, None),
    (31.423, 0.732, (1.64, 23.3)),
    (-78.128, 0.3, None),
    (0.0, 0.248, (1.517, 64.2)),
    (0.0, 0.143, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.19802, -8.0099e-03, -1.6001e-02, 4.4456e-02, -8.9641e-02, 7.8626e-02, -2.9994e-02),
    3: (-1.0, -7.6883e-02, 1.4821e-01, -4.6828e-02, -1.6173e-01, 1.918e-01, -6.33e-02),
    4: (50.0, -1.7868e-01, 3.591e-01, -2.9209e-01, 2.2248e-03, 1.6403e-01, -6.7745e-02),
    5: (-19.639, -8.8066e-02, 2.1239e-01, -1.8604e-01, 8.4454e-02, 4.8885e-02, 7.2581e-03),
    6: (-1.0, -1.3207e-01, 3.5258e-02, -1.1265e-02, 6.8727e-02, -2.3754e-02, 2.0157e-02),
    7: (-2.1192, -4.9263e-02, -1.1283e-01, 6.4287e-02, 5.4697e-03, -5.2041e-02, 1.8733e-02),
    8: (3.0982, 9.8721e-02, -4.2039e-01, 3.3086e-01, -4.5116e-01, 2.6965e-01, 5.2062e-02),
    9: (0.25114, 1.6646e-01, -3.1764e-01, 1.2945e-01, -2.0511e-02, 2.7247e-02, 2.2749e-02),
    10: (-50.0, -3.2465e-01, 7.445e-02, -1.044e-01, -2.2109e-02, 2.2105e-03, -4.6883e-03),
    11: (-6.8815, -1.5612e-01, 4.9819e-02, 3.1516e-03, -2.4433e-02, 1.6808e-02, -3.6805e-03),
    12: (-90.0, -5.5455e-02, 3.9917e-02, -8.0167e-03, -1.9292e-04, 3.0708e-04, -3.6479e-05),
    13: (-50.0, -1.2931e-01, 5.2352e-02, -7.8884e-03, 6.8734e-04, -8.9048e-05, 4.0997e-06),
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
