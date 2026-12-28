"""US10698180B2/embodiment-9: wide-angle lens, 7 elements, 0.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.9 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.466, 1.2, (1.904, 31.4)),  # 1
    (3.627, 2.279, None),
    (-6.537, 0.977, (1.544, 55.9)),
    (1.667, 1.475, None),
    (10.706, 3.0, (1.639, 23.5)),  # 5
    (-3.436, 0.678, None),
    (0.0, 0.143, None),  # 7: stop
    (50.001, 1.23, (1.804, 46.6)),
    (-15.04, 0.163, None),
    (0.0, -0.008, None),  # 10
    (3.178, 0.888, (1.639, 23.5)),
    (0.708, 0.03, (1.485, 53.2)),
    (0.709, 3.323, (1.544, 55.9)),
    (-1.809, 0.2, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.2, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.526, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-98.0, 2.1285e-02, -3.3882e-03, 2.3592e-04, -6.1494e-06, 0.0),
    4: (-0.26569, 5.5898e-02, 9.8431e-03, -4.0329e-03, -6.2661e-04, 0.0),
    5: (-10.854, -2.0796e-03, -1.5239e-03, 4.4901e-04, -7.178e-04, 0.0),
    6: (-0.56358, -6.9445e-03, -2.8605e-03, 1.2738e-03, -1.9431e-04, 0.0),
    11: (3.8554, -3.8406e-02, -7.7133e-03, 2.5489e-03, -2.2024e-03, 0.0),
    12: (-0.94585, 2.4603e-02, -1.662e-01, 1.2648e-01, -4.4024e-02, 5.5314e-03),
    13: (-0.80958, 6.3801e-02, -3.5228e-01, 2.5075e-01, -8.2616e-02, 8.3797e-03),
    14: (-5.6307, -4.8471e-02, 2.1776e-02, -6.0653e-03, 6.9982e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13}  # number: front surface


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
