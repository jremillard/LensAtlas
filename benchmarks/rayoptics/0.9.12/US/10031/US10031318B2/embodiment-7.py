"""US10031318B2/embodiment-7: miniature camera lens, 6 elements, 4.65 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.65 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.227, None),  # 1: stop
    (2.22, 0.499, (1.544, 55.9)),
    (12.875, 0.09, None),
    (8.931, 0.23, (1.66, 20.4)),
    (4.436, 0.227, None),  # 5
    (0.0, 0.127, None),
    (20.786, 0.867, (1.544, 55.9)),
    (-7.93, 0.094, None),
    (-8.492, 0.34, (1.639, 23.5)),
    (119.274, 0.383, None),  # 10
    (2.504, 0.64, (1.544, 55.9)),
    (6.6, 0.541, None),
    (4.648, 0.648, (1.515, 56.5)),
    (1.581, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.433, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.084354, -7.2292e-03, 3.7503e-04, -1.871e-02, 1.7132e-02, -1.0671e-02, -4.8699e-04, 0.0),
    3: (-90.0, -3.9683e-02, 1.9007e-02, -1.2395e-03, -1.8327e-02, 7.3977e-03, -3.2869e-03, 0.0),
    4: (-90.045, -6.0139e-02, 6.0184e-02, -7.6317e-03, -1.6924e-02, 1.6099e-02, -5.931e-03, 0.0),
    5: (-59.272, 2.5945e-02, -6.7546e-02, 1.2511e-01, -1.1749e-01, 6.1407e-02, -1.0926e-02, 0.0),
    7: (0.0, -4.147e-02, -2.7369e-02, -8.9222e-03, 1.7235e-02, -2.1045e-02, 1.1088e-02, 0.0),
    8: (25.234, -8.3078e-02, -5.8574e-02, 1.424e-01, -1.4006e-01, 6.9575e-02, -1.7595e-02, 1.6967e-03),
    9: (13.778, -1.8112e-01, 6.3472e-02, 1.1265e-01, -1.2853e-01, 5.3255e-02, -8.7203e-03, 0.0),
    10: (-1.4264, -1.9998e-01, 1.3088e-01, -2.6058e-02, -6.6194e-03, 5.7023e-03, -1.9728e-03, 3.0964e-04),
    11: (-14.471, 4.2848e-02, -7.7179e-02, 4.7902e-02, -2.5059e-02, 8.2103e-03, -1.6428e-03, 1.5748e-04),
    12: (-73.793, 8.4772e-02, -4.6902e-02, 1.0655e-02, -8.7444e-04, -7.9496e-05, 1.9545e-05, -1.0023e-06),
    13: (-1.6851, -1.566e-01, 5.0707e-02, -4.2214e-03, -9.1651e-04, 2.2746e-04, -1.7922e-05, 4.8789e-07),
    14: (-5.5848, -5.9563e-02, 1.4861e-02, -2.0712e-03, 1.7534e-05, 3.0545e-05, -3.367e-06, 1.1341e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
