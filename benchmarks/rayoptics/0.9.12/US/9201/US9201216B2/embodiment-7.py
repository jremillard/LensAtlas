"""US9201216B2/embodiment-7: miniature camera lens, 6 elements, 4.7 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.7 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.084, 0.411, (1.535, 55.7)),  # 1
    (1.686, 0.067, None),
    (1.592, 0.452, (1.544, 55.9)),
    (-16.021, -0.01, None),
    (0.0, 0.06, None),  # 5: stop
    (7.759, 0.377, (1.639, 23.5)),
    (2.776, 0.42, None),
    (-31.936, 0.506, (1.544, 55.9)),
    (-114.169, 0.384, None),
    (-6.178, 0.374, (1.639, 23.5)),  # 10
    (-5.808, 0.135, None),
    (2.093, 0.79, (1.535, 55.7)),
    (1.568, 0.5, None),
    (0.0, 0.165, (1.517, 64.2)),
    (0.0, 0.82, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1145, -3.7167e-02, 8.3642e-03, -3.3719e-02, 2.8105e-02, -8.042e-03, -6.1212e-04, 0.0),
    2: (-3.5628, -8.5356e-02, -4.2018e-02, 6.3907e-02, 1.7479e-02, -1.3598e-02, -1.2695e-02, 0.0),
    3: (-2.0635, -4.2914e-02, -2.2409e-03, 3.0791e-02, 2.3053e-02, 1.0001e-02, -8.1027e-03, 0.0),
    4: (10.175, -3.3575e-02, 8.6693e-02, -1.7313e-01, 1.1305e-01, 7.3364e-02, -5.5484e-02, 0.0),
    6: (17.133, -7.4024e-02, 9.3178e-02, -1.1151e-01, -8.8224e-02, 3.4129e-01, -2.123e-01, 0.0),
    7: (-13.18, 3.7735e-02, 1.9491e-02, -1.2417e-01, 2.5485e-01, -2.7488e-01, 1.2231e-01, 0.0),
    8: (-53.312, -4.4613e-02, -3.3446e-02, 1.4163e-01, -1.7925e-01, 2.0693e-02, 1.1497e-01, -7.2897e-02),
    9: (-10.765, -2.8018e-02, -7.1253e-02, 1.4059e-01, -1.3084e-01, 6.6507e-02, -1.3704e-02, 0.0),
    10: (-1.9273, 1.409e-01, -3.0997e-01, 4.3693e-01, -5.5508e-01, 4.4014e-01, -1.8921e-01, 3.2986e-02),
    11: (-1.0, -8.296e-02, 2.2145e-01, -3.2253e-01, 2.3357e-01, -9.3945e-02, 1.9522e-02, -1.5741e-03),
    12: (-26.866, -1.4181e-01, 4.1901e-02, -4.0994e-03, -6.5174e-05, 3.3178e-05, -1.2589e-06, 0.0),
    13: (-7.5011, -6.8494e-02, 1.7058e-02, -2.754e-03, 1.6847e-04, 3.0197e-06, -4.4099e-07, -2.2145e-09),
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
