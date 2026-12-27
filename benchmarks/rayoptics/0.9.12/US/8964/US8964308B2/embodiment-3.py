"""US8964308B2/embodiment-3: miniature camera lens, 5 elements, 3.54 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.54 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.065, None),  # 1: stop
    (3.133, 0.531, (1.565, 55)),
    (-2.454, 0.03, None),
    (4.734, 0.235, (1.634, 23.8)),
    (1.514, 0.22, None),  # 5
    (14.827, 0.696, (1.544, 55.9)),
    (-2.444, 0.336, None),
    (-0.601, 0.3, (1.634, 23.8)),
    (-0.901, 0.03, None),
    (1.752, 1.181, (1.544, 55.9)),  # 10
    (1.983, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-31.508, 8.9011e-02, -2.0305e-01, 1.9021e-01, -1.1567e-01, -4.5016e-02, 4.3478e-02, 0.0),
    3: (-1.0, 2.1071e-01, -3.9973e-01, 2.6842e-01, 4.2832e-02, -2.3753e-01, 1.1066e-01, 0.0),
    4: (1.7858, -7.513e-02, 2.2997e-01, -6.2862e-01, 8.0487e-01, -5.1372e-01, 1.1842e-01, 0.0),
    5: (-11.389, -3.0323e-02, 1.6819e-01, -4.6482e-01, 5.0611e-01, -2.8887e-01, 6.7151e-02, 0.0),
    6: (-41.404, -4.3731e-02, 3.3496e-02, 3.1601e-02, -1.872e-01, 1.6746e-01, -4.101e-02, 0.0),
    7: (-0.18601, 4.0629e-02, 1.5041e-02, -8.4633e-02, 3.0467e-02, -1.8286e-02, 1.2014e-02, 0.0),
    8: (-3.5651, -1.8384e-01, 7.2094e-01, -1.5293e+00, 1.6268e+00, -8.2546e-01, 1.6061e-01, 0.0),
    9: (-5.634, -3.5164e-01, 8.3352e-01, -1.2185e+00, 9.7789e-01, -3.6412e-01, 5.0556e-02, 0.0),
    10: (-8.6713, -2.9461e-01, 4.163e-01, -5.2937e-01, 4.1433e-01, -1.9356e-01, 4.9645e-02, -5.2863e-03),
    11: (-14.379, -2.0408e-02, -2.4526e-03, -4.3724e-04, 7.4719e-04, -2.565e-04, 3.722e-05, -2.0741e-06),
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
