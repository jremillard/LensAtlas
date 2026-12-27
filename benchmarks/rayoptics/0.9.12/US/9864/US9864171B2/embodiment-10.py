"""US9864171B2/embodiment-10: miniature camera lens, 5 elements, 6.86 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.86 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.608, None),  # 1: stop
    (1.55, 0.903, (1.544, 55.9)),
    (14.929, 0.183, None),
    (82.522, 0.23, (1.639, 23.5)),
    (2.945, 0.6, None),  # 5
    (8.038, 0.27, (1.639, 23.5)),
    (9.492, 1.533, None),
    (-7.93, 0.33, (1.544, 55.9)),
    (2.987, 0.081, None),
    (8.899, 0.94, (1.639, 23.5)),  # 10
    (-82.648, -0.15, None),
    (0.0, 0.45, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10244, 6.5087e-03, -4.2026e-03, 1.4346e-02, -1.0901e-02, 5.3153e-03, 0.0, 0.0),
    3: (-20.146, -2.824e-02, -9.7357e-03, 2.0707e-01, -3.3161e-01, 2.3561e-01, -6.7356e-02, 0.0),
    4: (-90.0, -1.0656e-01, 1.9393e-01, 1.2249e-01, -5.4978e-01, 4.9937e-01, -1.6503e-01, 0.0),
    5: (-0.68961, -4.2064e-02, 2.7004e-01, -7.5688e-02, -1.2818e-01, 9.2276e-02, 0.0, 0.0),
    6: (31.659, -8.4454e-04, 6.0102e-02, 1.2901e-01, -2.3167e-01, 1.5188e-01, -4.1137e-02, 0.0),
    7: (61.82, 1.2491e-02, 6.6204e-02, 6.8213e-02, -1.2032e-01, 8.5367e-02, -3.0779e-02, 0.0),
    8: (-3.6426, -1.5183e-01, -2.6433e-02, 8.1244e-02, -3.5861e-02, 3.0168e-03, 1.6298e-03, -3.1082e-04),
    9: (-0.50041, -1.8485e-01, 4.257e-02, 3.1215e-02, -2.7505e-02, 8.8682e-03, -1.3744e-03, 8.4948e-05),
    10: (0.058973, -9.4065e-02, 9.4456e-02, -4.8005e-02, 1.3889e-02, -2.3808e-03, 2.2194e-04, -8.6768e-06),
    11: (-89.999, -9.884e-02, 7.8507e-02, -3.2882e-02, 8.0008e-03, -1.1654e-03, 9.3439e-05, -3.1703e-06),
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
