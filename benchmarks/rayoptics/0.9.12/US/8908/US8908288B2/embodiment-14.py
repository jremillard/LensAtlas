"""US8908288B2/embodiment-14: miniature camera lens, 5 elements, 3.85 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.85 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.0, 0.35, (1.64, 23.3)),  # 1
    (5.409, 0.083, None),
    (0.0, 0.062, None),  # 3: stop
    (2.203, 0.634, (1.544, 55.9)),
    (-2.406, 0.119, None),  # 5
    (-2.449, 0.252, (1.64, 23.3)),
    (-14.124, 0.714, None),
    (-4.888, 1.123, (1.583, 30.2)),
    (-1.21, 0.313, None),
    (-2.891, 0.374, (1.583, 30.2)),  # 10
    (1.455, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.279, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.168, -5.9186e-02, 2.6487e-03, -2.7681e-04, 1.2675e-02, -1.5878e-02),
    2: (-29.891, -6.9498e-02, 1.3492e-02, 1.7056e-01, -3.294e-01, 2.3849e-01),
    4: (1.897, -7.7165e-02, 2.7499e-02, -5.9076e-02, 3.4826e-02, -9.1704e-02),
    5: (3.2923, -7.7004e-02, 5.4069e-02, -7.8396e-03, -7.462e-02, 2.6825e-02),
    6: (-0.49242, -1.1676e-01, 1.2294e-01, 4.0035e-02, -2.3523e-01, 1.8391e-01),
    7: (10.0, -4.2679e-02, 5.2812e-02, -1.7178e-02, -3.0436e-02, 2.1638e-02),
    8: (7.9045, -6.5437e-02, -1.6948e-02, -1.0944e-01, 7.124e-02, -3.4637e-02),
    9: (-4.4343, -5.7851e-02, -2.7777e-02, 9.7927e-03, -8.5014e-03, 3.6871e-03),
    10: (2.0335, -4.4555e-02, -3.4518e-02, 1.8748e-03, 1.3976e-02, -3.5292e-03),
    11: (-9.668, -6.8682e-02, 1.8431e-02, -4.3404e-03, 6.4416e-04, -4.6931e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
