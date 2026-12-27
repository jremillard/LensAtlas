"""US10627603B2/embodiment-5: miniature camera lens, 6 elements, 7.27 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.27 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.192, 0.713, (1.544, 55.9)),  # 1
    (6.487, 0.334, None),
    (11.589, 0.502, (1.544, 55.9)),
    (-7.018, -0.047, None),
    (0.0, 0.175, None),  # 5: stop
    (5.075, 0.199, (1.669, 19.5)),
    (2.352, 2.117, None),
    (15.797, 0.58, (1.634, 23.8)),
    (21.175, 0.227, None),
    (-7.244, 0.23, (1.544, 55.9)),  # 10
    (4.496, 0.402, None),
    (-31.102, 0.755, (1.669, 19.5)),
    (52.768, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.159, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.19157, -4.4023e-03, 2.1976e-04, -1.5075e-05, -8.5347e-05, 7.92e-06, 0.0, 0.0),
    2: (-15.476, -2.8399e-04, 8.3435e-03, -1.5209e-03, 3.0961e-05, -6.6665e-06, 0.0, 0.0),
    3: (43.537, 1.5146e-03, 1.6637e-02, -8.707e-03, 2.2135e-03, -4.9625e-04, -5.3163e-05, 0.0),
    4: (-15.499, 1.6284e-02, -7.0264e-03, 2.2796e-03, -1.375e-03, 7.4272e-05, 7.5927e-06, 0.0),
    6: (-89.967, -5.2917e-03, -5.9593e-02, 1.1185e-01, -8.3279e-02, 3.1658e-02, -4.7834e-03, 0.0),
    7: (-2.136, -7.9793e-02, 5.5429e-02, 1.4095e-02, -2.0701e-02, 7.8115e-03, 0.0, 0.0),
    8: (88.49, -7.5083e-02, 1.5832e-02, -2.2595e-02, 1.745e-03, 1.055e-03, 0.0, 0.0),
    9: (-90.0, -1.3382e-01, 1.0865e-01, -9.1334e-02, 4.2044e-02, -1.1077e-02, 1.5425e-03, -8.3068e-05),
    10: (12.792, -2.1521e-01, 1.1792e-01, 2.1455e-02, -5.5322e-02, 2.7684e-02, -6.305e-03, 5.5987e-04),
    11: (-2.6367, -1.0643e-01, 3.9944e-02, 2.3274e-03, -6.769e-03, 2.1939e-03, -3.0673e-04, 1.6446e-05),
    12: (-90.0, -4.3339e-02, 4.7249e-02, -3.812e-02, 1.4549e-02, -2.7916e-03, 2.6774e-04, -1.0296e-05),
    13: (-23.691, -1.8035e-01, 1.2903e-01, -5.5888e-02, 1.3633e-02, -1.862e-03, 1.3721e-04, -4.3692e-06),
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
