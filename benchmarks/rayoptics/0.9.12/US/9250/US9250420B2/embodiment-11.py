"""US9250420B2/embodiment-11: miniature camera lens, 5 elements, 3.45 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.45 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.741, 0.44, (1.544, 55.9)),
    (2.216, 0.069, None),
    (0.0, 0.184, None),
    (3.844, 0.496, (1.544, 55.9)),  # 5
    (-3.122, 0.039, None),
    (-17.465, 0.313, (1.64, 23.3)),
    (4.856, 0.529, None),
    (-1.175, 0.529, (1.544, 55.9)),
    (-0.911, 0.039, None),  # 10
    (2.148, 0.714, (1.64, 23.3)),
    (1.165, 0.784, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.93942, -3.1211e-02, 1.5483e-01, -5.4602e-01, 8.5978e-01, -6.8494e-01, 1.9532e-01, 0.0),
    3: (-2.1943, -4.9362e-02, -5.0574e-02, -1.8135e-01, 3.1746e-01, -4.2205e-01, 2.1909e-01, 0.0),
    5: (-36.002, -1.9818e-02, -4.0772e-01, 8.8567e-01, -2.1175e+00, 2.1624e+00, -7.0794e-01, 0.0),
    6: (0.99982, -1.6568e-01, 2.6401e-01, -7.6555e-01, 9.123e-01, -3.9415e-01, 3.8054e-02, 0.0),
    7: (-41.842, -1.2699e-01, 5.3293e-01, -1.5565e+00, 2.6215e+00, -2.399e+00, 1.1137e+00, -2.1676e-01),
    8: (-1.0709, -2.4064e-03, 6.6519e-02, -1.2509e-01, 9.0123e-02, -1.8427e-02, -1.3396e-02, 5.8233e-03),
    9: (-2.3808, 7.2122e-03, -2.2149e-01, 5.4451e-01, -3.9051e-01, 1.1739e-01, -1.2923e-02, 0.0),
    10: (-3.2379, -2.374e-01, 2.7448e-01, -3.1416e-01, 3.6311e-01, -2.0978e-01, 5.5687e-02, -5.5837e-03),
    11: (-3.6312, -1.0153e-01, 6.6692e-02, -2.8969e-02, 8.0387e-03, -1.34e-03, 1.2194e-04, -4.6909e-06),
    12: (-5.9618, -4.5279e-02, 2.0128e-02, -6.476e-03, 1.2752e-03, -1.4676e-04, 9.1569e-06, -2.5504e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
