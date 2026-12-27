"""US10324272B2/embodiment-2: miniature camera lens, 7 elements, 5.89 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.89 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.639, None),  # 1: stop
    (1.634, 1.12, (1.544, 56)),
    (175.187, 0.117, None),
    (15.805, 0.22, (1.639, 23.5)),
    (2.92, 0.306, None),  # 5
    (26.089, 0.383, (1.544, 56)),
    (15.227, 0.18, None),
    (-10.643, 0.655, (1.639, 23.5)),
    (-24.919, 0.052, None),
    (-63.172, 0.935, (1.583, 30.2)),  # 10
    (-11.637, 0.645, None),
    (-14.64, 0.261, (1.544, 56)),
    (4.049, 0.171, None),
    (-51.045, 0.515, (1.639, 23.5)),
    (-23.27, 0.2, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.153, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1117, 7.1118e-03, -6.239e-03, 1.462e-02, -1.0119e-02, 3.4763e-03, 0.0, 0.0),
    3: (90.0, -1.3279e-02, -3.0305e-03, 1.9792e-01, -3.3418e-01, 2.3455e-01, -6.3038e-02, 0.0),
    4: (-73.778, -1.0228e-01, 1.9558e-01, 1.3328e-01, -5.4973e-01, 4.8326e-01, -1.5111e-01, 0.0),
    5: (-4.3908, -5.4633e-02, 2.9085e-01, -6.2387e-02, -1.1875e-01, 8.6366e-02, 0.0, 0.0),
    6: (-90.0, -2.6325e-02, 7.7658e-02, 1.2416e-01, -2.3898e-01, 1.5005e-01, -3.8373e-02, 0.0),
    7: (33.937, -2.4901e-02, 3.9355e-02, 6.4216e-02, -1.2873e-01, 7.8054e-02, -2.4073e-02, 0.0),
    8: (68.985, -3.1142e-02, 8.2221e-03, 4.286e-03, -4.9774e-04, 0.0, 0.0, 0.0),
    9: (-16.766, 1.3429e-02, 1.2215e-03, 9.819e-04, 1.3405e-03, 0.0, 0.0, 0.0),
    10: (82.704, 5.2861e-03, 4.477e-03, 1.1306e-03, -1.2579e-04, 0.0, 0.0, 0.0),
    11: (35.947, -1.997e-02, 2.0401e-03, 1.5536e-03, -7.4957e-05, 0.0, 0.0, 0.0),
    12: (49.847, -1.5894e-01, -2.8627e-02, 7.824e-02, -3.5285e-02, 3.249e-03, 1.6216e-03, -3.4136e-04),
    13: (1.4468, -1.9281e-01, 3.993e-02, 3.2058e-02, -2.7472e-02, 8.8365e-03, -1.3765e-03, 8.676e-05),
    14: (-90.0, -9.5274e-02, 9.4441e-02, -4.9274e-02, 1.3949e-02, -2.3331e-03, 2.2428e-04, -9.3757e-06),
    15: (90.0, -7.4727e-02, 6.8192e-02, -3.22e-02, 8.0756e-03, -1.1629e-03, 9.25e-05, -3.1172e-06),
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
