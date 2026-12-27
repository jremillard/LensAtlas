"""US9176300B2/embodiment-2: wide-angle lens, 6 elements, 1.97 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.97 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.609, 0.714, (1.497, 81.3)),  # 1
    (1.699, 2.889, None),
    (-5.006, 2.326, (1.507, 70.5)),
    (-5.405, 0.319, None),
    (0.0, -0.166, None),  # 5: stop
    (3.346, 1.246, (1.544, 55.9)),
    (-3.328, 0.676, None),
    (-4.951, 0.5, (1.65, 21.4)),
    (6.767, 0.05, None),
    (3.19, 1.832, (1.544, 55.9)),  # 10
    (-3.091, 0.1, None),
    (-64.323, 0.555, (1.65, 21.4)),
    (4.672, 0.222, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.436, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-30.181, 1.0822e-03, -3.5888e-06, -1.2965e-06, 4.9671e-08, 0.0, 0.0),
    2: (-0.83689, 2.2619e-03, 5.5704e-04, 2.3199e-04, -4.6701e-05, 0.0, 0.0),
    3: (1.6566, -9.3831e-03, 2.0406e-03, 2.668e-04, -5.554e-05, 0.0, 0.0),
    4: (-22.669, 1.7807e-02, 1.7131e-03, 3.8719e-03, -1.9734e-05, 0.0, 0.0),
    6: (2.7586, 1.2013e-02, -6.6649e-03, 1.5006e-03, -5.1013e-04, 0.0, 0.0),
    7: (0.35999, -1.6687e-03, -2.7252e-03, 1.1217e-03, 2.8161e-04, 0.0, 0.0),
    8: (-1.2751, 4.3886e-02, -3.3085e-02, 3.3266e-03, -4.3107e-04, 2.6745e-04, -1.7561e-05),
    9: (3.8563, 2.4144e-02, -1.4713e-02, 4.4803e-03, -5.6828e-04, 0.0, 0.0),
    10: (-14.254, 1.5627e-02, -1.589e-02, 1.0501e-02, -1.9363e-03, 1.1174e-04, -7.4617e-06),
    11: (0.08561, 1.4074e-02, -1.5002e-02, 9.5485e-04, 9.3348e-04, 0.0, 0.0),
    12: (-90.0, -6.1008e-02, -1.0361e-02, 2.459e-03, -1.0313e-04, 0.0, 0.0),
    13: (3.5389, -7.4511e-02, 6.8223e-03, 1.5262e-03, -6.8184e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
