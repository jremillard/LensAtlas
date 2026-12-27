"""US11630289B2/embodiment-1: miniature camera lens, 5 elements, 7.5 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 7.5 / 2.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.515, None),  # 1
    (12.73, 1.232, (1.545, 56.1)),
    (-8.322, 2.29, None),
    (-46.085, 0.372, (1.544, 56)),
    (1.992, 5.787, None),  # 5
    (0.0, -0.394, None),  # 6: stop
    (3.272, 2.502, (1.544, 56)),
    (-4.542, 0.427, None),
    (-4.198, 0.542, (1.686, 18.4)),
    (34.259, 1.397, None),  # 10
    (19.082, 0.854, (1.686, 18.4)),
    (-12.033, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.761, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 3.2047e-03, -1.9268e-04, 3.8338e-05, -2.6068e-06, -3.2172e-08, 1.1975e-08, 0.0),
    3: (0.0, 7.1078e-03, -8.6847e-04, 1.6573e-04, -2.29e-05, 1.7386e-06, -5.0355e-08, 0.0),
    4: (0.0, -7.619e-02, 4.5462e-02, -2.1017e-02, 6.5079e-03, -1.1826e-03, 9.4223e-05, 0.0),
    5: (0.0, -1.1372e-01, 5.6887e-02, -2.9369e-02, 9.7107e-03, -1.9181e-03, 1.5461e-04, 0.0),
    7: (0.0, -4.279e-03, 1.3359e-03, -1.3549e-03, 7.8283e-04, -2.3273e-04, 2.8475e-05, -3.4129e-07),
    8: (0.0, 7.0203e-03, 3.8251e-03, -6.4021e-03, 5.2091e-03, -2.3084e-03, 5.3734e-04, -5.106e-05),
    9: (0.0, 6.3622e-02, -3.4629e-02, 1.4537e-02, -4.2245e-03, 7.7101e-04, -6.4609e-05, 0.0),
    10: (0.0, 7.0316e-02, -3.7496e-02, 1.7154e-02, -7.885e-03, 3.1222e-03, -7.9131e-04, 8.7752e-05),
    11: (0.0, 1.6736e-02, -1.1716e-02, 5.8994e-03, -3.2712e-03, 1.1961e-03, -2.6e-04, 2.3273e-05),
    12: (0.0, 7.1574e-03, -4.9477e-03, 1.0448e-03, -2.2425e-04, -3.402e-06, 3.2643e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
