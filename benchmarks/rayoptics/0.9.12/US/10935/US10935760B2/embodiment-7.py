"""US10935760B2/embodiment-7: miniature camera lens, 7 elements, 4.75 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.75 / 1.67

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.539, None),  # 1: stop
    (2.073, 0.72, (1.544, 55.9)),
    (5.877, 0.191, None),
    (-7.866, 0.24, (1.68, 18.4)),
    (-372.902, 0.038, None),  # 5
    (2.422, 0.333, (1.544, 55.9)),
    (3.505, 0.118, None),
    (5.866, 0.3, (1.65, 21.5)),
    (5.087, 0.482, None),
    (4.502, 0.381, (1.639, 23.5)),  # 10
    (3.559, 0.238, None),
    (18.011, 1.19, (1.544, 55.9)),
    (-1.514, 0.332, None),
    (-4.43, 0.47, (1.534, 55.9)),
    (1.547, 0.6, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.117, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.45411, -1.1325e-02, 1.266e-02, -3.0089e-02, 3.6435e-02, -2.6803e-02, 1.0649e-02, -1.8152e-03),
    3: (9.6634, -3.5322e-02, -9.9311e-03, 8.2312e-04, 7.6181e-03, -3.1221e-03, -9.3683e-04, 4.5297e-04),
    4: (-14.18, 1.6329e-02, -7.4414e-02, 9.1183e-02, -4.7122e-02, 9.3616e-03, 0.0, 0.0),
    5: (-1.0, -4.4048e-03, -7.3547e-02, 1.1958e-01, -8.0417e-02, 2.3655e-02, -1.9981e-03, 0.0),
    6: (-17.097, 4.3657e-02, -1.7472e-01, 1.4342e-01, -1.0276e-01, 5.7891e-02, -1.88e-02, 2.6353e-03),
    7: (-8.4023, -6.2539e-02, 3.5853e-02, -1.6386e-01, 1.9672e-01, -1.0696e-01, 2.7651e-02, -2.7837e-03),
    8: (-48.146, -1.8236e-02, 4.2106e-02, -5.0953e-02, 4.389e-02, -2.4959e-02, 6.9008e-03, -9.3143e-04),
    9: (-26.395, 1.8417e-02, 1.8647e-03, 5.9536e-02, -8.8239e-02, 5.462e-02, -1.7074e-02, 2.2348e-03),
    10: (-3.7367, -5.3905e-02, -2.4911e-02, 4.0593e-02, -1.625e-02, -2.2959e-03, 3.1199e-03, -5.9714e-04),
    11: (1.1875, -2.4839e-02, -7.8176e-02, 8.0186e-02, -4.1508e-02, 1.1543e-02, -1.6099e-03, 8.7295e-05),
    12: (-50.0, 5.8368e-02, -6.6423e-02, 3.6037e-02, -1.1289e-02, 1.6624e-03, -5.7543e-05, -5.5443e-06),
    13: (-5.4958, 1.9929e-02, -1.7221e-02, 5.8638e-03, -8.5213e-04, 1.6039e-05, 8.8741e-06, -7.3057e-07),
    14: (0.73191, 4.4612e-03, -2.5931e-02, 1.0194e-02, -1.574e-03, 1.1584e-04, -3.7096e-06, 3.0114e-08),
    15: (-8.9183, -2.9543e-02, 7.7656e-03, -2.1265e-03, 4.092e-04, -4.9955e-05, 3.2449e-06, -8.3017e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
