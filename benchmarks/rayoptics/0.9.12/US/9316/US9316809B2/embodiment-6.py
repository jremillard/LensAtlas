"""US9316809B2/embodiment-6: miniature camera lens, 4 elements, 2.76 mm, f/2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.76 / 2.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.092, None),  # 1: stop
    (1.471, 0.702, (1.544, 55.9)),
    (-2.971, 0.177, None),
    (-0.908, 0.313, (1.634, 23.8)),
    (-1.216, 0.177, None),  # 5
    (-29.023, 0.488, (1.634, 23.8)),
    (5.538, 0.27, None),
    (1.132, 0.423, (1.634, 23.8)),
    (0.949, 0.352, None),
    (0.0, 0.175, (1.517, 64.2)),  # 10
    (0.0, 0.426, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1469, 7.6232e-03, 6.3164e-03, -9.9391e-01, 2.0407e+00, -1.543e+00, -3.9444e+00, 3.1711e+00),
    3: (-0.31147, -2.8418e-01, -4.6027e-01, 1.5656e+00, -4.3983e+00, 1.0518e+01, -1.3716e+01, 6.1682e+00),
    4: (-3.8912, -5.8294e-02, -6.356e-01, 3.9581e+00, -8.2983e+00, 1.2095e+01, -1.1461e+01, 4.734e+00),
    5: (-13.183, 2.9955e-01, -7.1941e-01, 1.8788e+00, -7.6061e-01, -3.342e+00, 5.575e+00, -2.4866e+00),
    6: (-1.0, 8.7921e-01, -3.4288e+00, 8.0027e+00, -1.2385e+01, 1.0981e+01, -4.6026e+00, 3.3332e-01),
    7: (-1.0, 1.4987e-01, -3.3043e-01, 4.1729e-01, -4.1011e-01, 2.5678e-01, -8.7975e-02, 1.2457e-02),
    8: (-5.7896, -1.8825e-01, 2.2171e-02, 4.9551e-02, -2.4388e-02, 3.7549e-03, 9.9793e-05, -5.6978e-05),
    9: (-4.7966, -1.4835e-01, 3.5623e-02, 1.0679e-02, -1.5763e-02, 6.0143e-03, -8.7215e-04, 3.4841e-05),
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
