"""US10502933B2/embodiment-5: miniature camera lens, 7 elements, 3.694 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.694 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.04752593, 0.8, (2.001, 29.13)),  # 1
    (9.36942059, 11.132, None),
    (-24.07538326, 0.8, (1.702, 41.15)),
    (14.17078456, 2.918, None),
    (48067.86686, 10.874, (2.002, 19.32)),  # 5
    (-20.05419554, 11.836, None),
    (0.0, 0.2, None),  # 7: stop
    (128.1427365, 2.357, (1.497, 81.56)),
    (-13.7186201, 0.2, None),
    (10.05654735, 3.919, (1.497, 81.56)),  # 10
    (-12.61469465, 0.2, None),
    (-14.92455429, 6.785, (2.002, 19.32)),
    (65.44491518, 2.195, None),
    (9.151216693, 4.509, (1.487, 70.44)),
    (15.68184913, 1.274, None),  # 15
    (0.0, 1.0, (1.517, 64.2)),
    (0.0, 1.009, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.4977522, -7.818697e-06, 0.0, 0.0, 0.0),
    2: (0.005230785, 1.355186e-05, 0.0, 0.0, 0.0),
    3: (0.0, -1.10028e-05, 1.251689e-07, 3.903884e-09, -1.957948e-11),
    4: (0.0, 1.945605e-05, -6.684149e-07, 4.244273e-09, 2.623831e-10),
    6: (0.0, -1.993607e-05, -8.120822e-07, 0.0, 0.0),
    7: (0.0, 6.352256e-06, -2.483224e-07, 0.0, 0.0),
    8: (0.0, 5.514564e-05, -1.081438e-05, 0.0, 0.0),
    9: (0.0, -1.053793e-04, -2.54285e-06, 0.0, 0.0),
    10: (0.0, -3.465284e-04, -4.48923e-07, 0.0, 0.0),
    11: (0.0, -1.271129e-04, 1.605971e-06, 0.0, 0.0),
    12: (0.0, 1.966834e-04, 8.811723e-07, 0.0, 0.0),
    13: (0.0, 1.246335e-04, -2.133064e-08, 0.0, 0.0),
    14: (0.0, -2.473171e-04, -1.847262e-06, -1.795922e-08, -1.782672e-09),
    15: (0.0, 8.439771e-05, 5.573526e-07, -4.78974e-08, -2.77346e-09),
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
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
