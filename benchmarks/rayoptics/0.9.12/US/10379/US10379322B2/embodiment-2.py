"""US10379322B2/embodiment-2: camera lens, 5 elements, 10.09 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 10.09 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.134, 0.901, (1.545, 56)),  # 1
    (65.005, 0.028, None),
    (0.0, 0.271, None),  # 3: stop
    (-5.029, 0.35, (1.639, 23.3)),
    (3.195, 0.422, None),  # 5
    (0.0, 0.202, None),
    (3.123, 0.884, (1.66, 20.4)),
    (-7.388, 0.04, None),
    (-22.929, 0.771, (1.544, 55.9)),
    (-2.608, 0.04, None),  # 10
    (26.987, 0.508, (1.639, 23.3)),
    (1.939, 2.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.667, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.43492, 2.024e-03, 3.0745e-03, -3.4964e-03, 1.1347e-03, -1.7939e-04, 0.0, 0.0),
    2: (-17.837, 1.2371e-02, -2.5422e-03, 1.5729e-03, -1.5422e-03, 2.3627e-04, 0.0, 0.0),
    4: (-51.345, -1.1773e-01, 1.4085e-01, -8.1908e-02, 2.6562e-02, -4.6977e-03, 3.5545e-04, 0.0),
    5: (-7.1118, -1.2316e-01, 1.2874e-01, -5.4261e-02, 5.9801e-03, 3.0622e-03, -1.0623e-03, 9.7213e-05),
    7: (-2.101, -4.7105e-02, -3.7118e-03, 2.4719e-02, -1.5507e-02, 4.3067e-03, -5.3081e-04, 2.2613e-05),
    8: (-60.684, 3.0165e-02, -1.1746e-01, 1.258e-01, -6.8593e-02, 2.0578e-02, -3.2866e-03, 2.2518e-04),
    9: (-90.0, 7.8571e-02, -1.5267e-01, 1.4073e-01, -6.7318e-02, 1.726e-02, -2.3291e-03, 1.3821e-04),
    10: (-25.148, 5.3336e-03, -7.5867e-02, 1.0353e-01, -6.3085e-02, 1.9829e-02, -3.2043e-03, 2.1591e-04),
    11: (86.815, 4.6721e-02, -1.7123e-01, 2.2469e-01, -1.5602e-01, 5.9204e-02, -1.1661e-02, 9.3793e-04),
    12: (-12.797, 8.8766e-02, -1.4228e-01, 1.5124e-01, -1.0363e-01, 4.223e-02, -9.2343e-03, 8.3277e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
