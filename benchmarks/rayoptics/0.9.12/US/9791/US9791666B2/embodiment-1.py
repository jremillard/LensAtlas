"""US9791666B2/embodiment-1: miniature camera lens, 4 elements, 3.45 mm, f/2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.45 / 2.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.19, None),  # 1: stop
    (1.123, 0.56, (1.544, 55.9)),
    (-9.22, 0.05, None),
    (4.086, 0.23, (1.639, 23.5)),
    (1.325, 0.774, None),  # 5
    (-11.884, 0.685, (1.639, 23.5)),
    (-2.504, 0.348, None),
    (-0.959, 0.28, (1.639, 23.5)),
    (-2.192, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.124, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.173, 1.7222e-01, 2.2662e-02, -1.7098e-01, 3.3351e-01, -2.4064e-01, -5.8272e-02),
    3: (-10.621, 1.1024e-02, 1.7815e-01, -6.4369e-01, 1.1001e+00, -1.0941e+00, 4.2789e-01),
    4: (-50.0, -5.7152e-02, 2.8392e-01, -4.5891e-01, 3.9e-01, 2.0339e-01, -3.1568e-01),
    5: (-0.93024, -8.6641e-02, 1.5015e-01, 1.7902e+00, -8.5615e+00, 1.8464e+01, -1.3938e+01),
    6: (-50.0, -1.4742e-01, -1.2787e-01, -9.6081e-02, 9.3203e-02, -9.1539e-01, -6.1263e-02),
    7: (-3.9458, -1.3117e-01, 6.9403e-01, -2.7347e+00, 5.5401e+00, -5.4094e+00, 1.9981e+00),
    8: (-0.19861, -1.3293e-01, 2.2819e+00, -7.7355e+00, 1.3794e+01, -1.1804e+01, 3.9025e+00),
    9: (1.3957, -1.243e-01, 6.5623e-01, -1.6393e+00, 2.016e+00, -1.1888e+00, 2.6765e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
