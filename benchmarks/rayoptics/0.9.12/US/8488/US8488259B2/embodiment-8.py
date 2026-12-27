"""US8488259B2/embodiment-8: miniature camera lens, 5 elements, 4.28 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.28 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.6906, 0.521, (1.544, 55.9)),  # 1
    (13.5416, 0.044, None),
    (0.0, 0.061, None),  # 3: stop
    (3.3355, 0.268, (1.634, 23.8)),
    (1.81987, 0.201, None),  # 5
    (0.0, 0.293, None),
    (-17.4326, 0.414, (1.544, 55.9)),
    (-6.6454, -0.172, None),
    (0.0, 0.73, None),
    (-3.4815, 0.773, (1.544, 55.9)),  # 10
    (-0.76394, -0.843, None),
    (0.0, 1.015, None),
    (-2.23208, 0.351, (1.544, 55.9)),
    (1.2911, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.782, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.01969, -2.77284e-02, 1.42037e-02, -4.8246e-02, 3.90653e-02, -4.83806e-03, -8.34533e-04),
    2: (-7.43546, -6.77401e-02, 2.05987e-01, -3.16543e-01, 3.90403e-01, -2.19081e-01, 5.63344e-02),
    4: (11.961, -2.12772e-01, 3.29725e-01, -5.37759e-01, 6.67581e-01, -6.24181e-01, 2.11322e-01),
    5: (2.61889, -1.70066e-01, 1.69138e-01, -2.34664e-01, 2.1311e-01, -2.20657e-01, 5.88417e-02),
    7: (253.078, -8.71528e-02, 1.61808e-02, -1.22079e-02, 2.07558e-02, -1.96562e-02, 2.08425e-02),
    8: (0.819022, -9.77433e-02, 3.18097e-02, -4.72988e-02, 1.97705e-02, -4.50365e-03, 2.94169e-03),
    10: (-20.666, -1.95459e-01, 1.12176e-01, -5.58088e-02, 5.44538e-03, 9.41714e-05, -5.36539e-04),
    11: (-3.56868, -1.35173e-01, 7.9306e-02, -2.53671e-02, 3.41726e-03, 1.69566e-04, -2.44271e-05),
    13: (-28.3365, -1.71159e-02, -3.26247e-03, 2.17227e-03, -1.81901e-04, -1.3408e-05, 1.70785e-06),
    14: (-11.3432, -4.47457e-02, 7.30888e-03, -1.27973e-03, 9.77894e-05, 4.5853e-07, -2.07833e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 13}  # number: front surface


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
