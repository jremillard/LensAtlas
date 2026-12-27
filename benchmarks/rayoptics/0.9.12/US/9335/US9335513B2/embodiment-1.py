"""US9335513B2/embodiment-1: miniature camera lens, 6 elements, 5.72 mm, f/6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.72 / 6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.086509, 2.0, (1.535, 56.3)),  # 1
    (1.204756, 2.41, None),
    (6.331207, 0.7, (1.65, 21.4)),
    (3.699331, 0.128, None),
    (0.0, 0.09, None),  # 5: stop
    (10.808304, 1.194, (1.544, 55.9)),
    (37.98431, 0.31, None),
    (2.448117, 1.348, (1.544, 55.9)),
    (-10.092182, 0.15, None),
    (3.081457, 0.633, (1.65, 21.4)),  # 10
    (2.199585, 0.941, None),
    (2.348031, 1.058, (1.544, 55.9)),
    (2.487015, 0.55, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.911, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.93309, -2.21243e-03, 2.12556e-03, -3.87318e-04, 1.8688e-05, 0.0),
    2: (-3.83665, 1.052e-01, -2.77844e-02, 2.08808e-03, 1.67973e-05, 0.0),
    3: (14.7309, -1.3084e-02, -2.36645e-02, -7.59805e-03, 7.30841e-03, 0.0),
    4: (23.663, 1.10753e-02, -3.12519e-01, 6.5935e-01, -7.45752e-01, 0.0),
    6: (-51.0, 6.52771e-02, -4.51043e-01, 2.02606e+00, -3.53581e+00, 0.0),
    7: (-51.0, -1.35568e-01, 5.60962e-02, -4.27656e-02, 7.56635e-03, 0.0),
    8: (-8.24415, -4.52663e-02, 6.73989e-03, -5.40128e-03, 0.0, 0.0),
    9: (-15.1792, -7.70699e-02, 1.44426e-02, -5.90824e-04, 0.0, 0.0),
    10: (-10.18189, -6.29945e-02, 7.32922e-03, 2.76823e-03, -5.80205e-04, 0.0),
    11: (-10.13512, -9.63288e-03, 1.90708e-03, 2.71157e-05, -4.3823e-05, -2.78886e-07),
    12: (-17.8561, -1.16422e-02, 3.51857e-04, 3.38277e-04, -3.60586e-05, 0.0),
    13: (-45.7258, -6.21272e-03, -2.70674e-03, 3.98475e-04, -7.38041e-06, -1.5393e-06),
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
