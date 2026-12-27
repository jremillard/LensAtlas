"""US12436368B2/table-1: miniature camera lens, 7 elements, 1.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.063, 0.8, (1.776, 49.6)),  # 1
    (3.5, 2.083, None),
    (-9.876, 0.8, (1.539, 56)),
    (3.938, 0.989, None),
    (-13.51, 1.78, (1.677, 28.2)),  # 5
    (-4.027, 0.664, None),
    (0.0, 0.279, None),  # 7: stop
    (-5.688, 1.666, (1.539, 56)),
    (-3.078, 0.11, None),
    (4.221, 1.889, (1.537, 56.1)),  # 10
    (-3.758, 0.18, None),
    (-4.133, 0.8, (1.668, 20.4)),
    (4.966, 0.654, None),
    (4.666, 2.036, (1.539, 56)),
    (-6.594, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.739e-02, -2.832e-03, 2.053e-04, -5.396e-06),
    4: (0.0, 3.028e-02, 1.705e-05, 8.705e-06, -8.959e-05),
    5: (0.0, 3.757e-03, 1.055e-03, -6.701e-05, -7.083e-05),
    6: (0.0, 1.285e-02, -6.083e-04, -1.339e-04, 5.373e-06),
    8: (0.0, 1.846e-02, -6.337e-03, 7.892e-04, -1.422e-04),
    9: (0.0, 1.228e-03, -3.674e-04, -2.963e-05, 0.0),
    10: (0.0, -6.676e-03, 7.2e-04, 7.777e-05, -1.018e-05),
    11: (0.0, -1.132e-02, 7.159e-03, -1.457e-03, 1.005e-04),
    12: (0.0, -5.399e-03, 3.918e-03, -9.861e-04, 4.242e-05),
    13: (0.0, 4.555e-03, -2.389e-03, 4.816e-04, -3.977e-05),
    14: (-0.8762, -2.806e-03, 1.854e-04, 1.04e-05, -3.741e-06),
    15: (-10.3, -3.32e-03, 8.473e-04, -6.446e-05, -7.61e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
