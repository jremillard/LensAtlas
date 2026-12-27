"""US12461342B2/table-7: miniature camera lens, 7 elements, 1.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.578, 0.845, (1.776, 49.6)),  # 1
    (3.671, 1.943, None),
    (-59.77, 0.857, (1.623, 60.3)),
    (4.112, 1.37, None),
    (-5.589, 1.522, (1.613, 26.9)),  # 5
    (-3.3, 0.775, None),
    (-4.479, 1.411, (1.621, 63.9)),
    (-2.934, 0.115, None),
    (0.0, 0.459, None),  # 9: stop
    (3.706, 2.003, (1.503, 56.4)),  # 10
    (-3.4, 0.201, None),
    (-3.373, 0.8, (1.666, 20.8)),
    (5.095, 0.226, None),
    (4.338, 2.373, (1.623, 60.3)),
    (-8.984, 0.6, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.4, (1.5, 67)),
    (0.0, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.3992e-02, -1.1006e-03, -9.6373e-06, 2.4511e-06),
    4: (0.0, 2.2404e-02, 9.654e-04, 5.0835e-05, -1.1659e-04),
    5: (0.0, -2.9662e-03, 1.8313e-03, -3.2202e-04, 0.0),
    6: (0.0, 1.3851e-02, 3.3025e-04, -9.0142e-05, 4.1842e-05),
    7: (0.0, 9.6007e-03, -4.0362e-03, 5.003e-04, -1.3487e-04),
    8: (0.0, -7.2238e-04, -7.0245e-05, -6.7224e-05, -4.3474e-06),
    10: (0.0, -3.4698e-03, 1.4497e-03, -3.8434e-04, 6.2085e-05),
    11: (0.0, -1.6692e-02, 1.3809e-02, -4.3015e-03, 5.1751e-04),
    12: (0.0, -1.3794e-02, 1.3642e-02, -4.7703e-03, 5.6995e-04),
    13: (0.0, -5.8793e-03, 4.4728e-03, -7.9598e-04, 5.2029e-05),
    14: (-1.7766, -1.1092e-02, 3.3618e-03, -4.6675e-04, 2.1634e-05),
    15: (-6.7029, -5.0199e-04, 1.1036e-03, -2.2599e-04, 8.1714e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14}  # number: front surface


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
