"""US10852514B2/embodiment-8: miniature camera lens, 5 elements, 4.43 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 4.43 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.412, None),  # 1: stop
    (1.815, 0.692, (1.545, 56.1)),
    (8.895, 0.116, None),
    (8.567, 0.18, (1.688, 18.7)),
    (3.664, 0.205, None),  # 5
    (0.0, 0.165, None),
    (0.0, 0.691, (1.544, 56)),
    (-14.251, 0.478, None),
    (-38.875, 0.828, (1.544, 56)),
    (-2.954, 1.164, None),  # 10
    (-3.193, 0.426, (1.544, 56)),
    (3.637, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.196, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.8419, -1.3593e-02, -3.4e-03, 1.2806e-03, -1.2189e-02, 1.2019e-02, -5.1786e-03, 0.0, 0.0, 0.0),
    3: (54.064, -6.9227e-02, 8.8024e-02, -6.1411e-02, 5.6983e-03, 1.6893e-02, -9.5471e-03, 0.0, 0.0, 0.0),
    4: (-63.988, -1.4251e-01, 2.9312e-01, -2.9316e-01, 1.8238e-01, -6.8471e-02, 1.1876e-02, 0.0, 0.0, 0.0),
    5: (-8.8619, -9.2592e-02, 2.6912e-01, -3.2809e-01, 3.2398e-01, -2.4009e-01, 1.0935e-01, -1.8878e-02, 0.0, 0.0),
    7: (0.0, -8.9506e-02, 8.5243e-02, -2.6813e-01, 4.9771e-01, -5.4626e-01, 3.0598e-01, -6.8121e-02, 0.0, 0.0),
    8: (0.0, -5.6718e-02, -6.2399e-02, 1.428e-01, -1.9518e-01, 1.4818e-01, -5.9986e-02, 1.0219e-02, 0.0, 0.0),
    9: (60.0, -3.1643e-02, -6.1878e-02, 1.0999e-01, -1.7049e-01, 1.6812e-01, -1.0292e-01, 3.7959e-02, -7.6919e-03, 6.5628e-04),
    10: (-6.1344, -1.9916e-02, -2.1619e-02, 2.4826e-02, -2.0852e-02, 1.1265e-02, -3.3587e-03, 5.4069e-04, -4.3834e-05, 1.3705e-06),
    11: (-1.0437, -6.3853e-02, 4.4361e-03, 9.8785e-03, -3.8875e-03, 7.3571e-04, -8.2046e-05, 5.4879e-06, -2.0375e-07, 3.223e-09),
    12: (-0.13218, -6.3903e-02, 1.2602e-02, -1.7247e-03, 1.5806e-04, -1.2003e-05, 7.7429e-07, -3.0891e-08, 5.6112e-10, -5.5522e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
