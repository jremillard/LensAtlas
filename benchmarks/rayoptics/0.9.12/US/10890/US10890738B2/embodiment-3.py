"""US10890738B2/embodiment-3: miniature camera lens, 5 elements, 6.11 mm, f/2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.11 / 2.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.524, None),  # 1: stop
    (1.818, 1.2, (1.534, 55.9)),
    (-142.576, 0.276, None),
    (14.068, 0.2, (1.642, 22.5)),
    (3.306, 0.273, None),  # 5
    (0.0, 0.088, None),
    (-8.339, 0.2, (1.688, 18.7)),
    (8.217, 0.285, None),
    (5.647, 1.716, (1.688, 18.7)),
    (-178.818, 0.503, None),  # 10
    (2.431, 0.302, (1.559, 40.4)),
    (1.734, 0.6, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.668, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.052256, 1.6392e-04, 1.3271e-03, -1.5391e-03, 9.7061e-04, -2.6803e-04, 0.0, 0.0),
    3: (0.0, 3.4264e-02, -3.1827e-02, 2.0344e-02, -7.6761e-03, 1.0305e-03, 0.0, 0.0),
    4: (90.0, 6.6584e-02, -1.458e-01, 1.6895e-01, -1.0861e-01, 4.851e-02, -1.197e-02, 0.0),
    5: (-40.658, 1.8257e-01, -3.3701e-01, 4.5789e-01, -3.3098e-01, 1.3568e-01, 0.0, 0.0),
    7: (-4.5535, -9.6896e-02, 1.1379e-01, 9.8842e-03, -7.38e-02, 4.4448e-02, 0.0, 0.0),
    8: (0.0, -8.777e-02, 1.6189e-01, -1.6853e-02, -7.7247e-02, 5.7645e-02, -1.6206e-02, 0.0),
    9: (0.0, -2.9762e-02, 2.7502e-02, -4.5589e-03, -5.4645e-03, 3.7158e-03, -8.2292e-04, 0.0),
    10: (-1.0, -2.1651e-02, 1.7944e-02, -6.8061e-03, 1.4742e-03, -2.8318e-06, -3.4922e-05, 0.0),
    11: (-2.2479, -2.2765e-01, 8.6142e-02, -1.2129e-02, -3.789e-03, 2.0872e-03, -3.3522e-04, 1.6847e-05),
    12: (-1.3919, -2.3965e-01, 1.1776e-01, -4.5121e-02, 1.2455e-02, -2.3456e-03, 2.6612e-04, -1.3272e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
