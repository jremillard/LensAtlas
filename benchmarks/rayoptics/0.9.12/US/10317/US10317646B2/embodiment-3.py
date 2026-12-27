"""US10317646B2/embodiment-3: wide-angle lens, 6 elements, 2.09 mm, f/2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.09 / 2.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-19.467, 0.385, (1.545, 56.1)),  # 1
    (1.391, 0.343, None),
    (1.201, 0.439, (1.584, 28.2)),
    (1.838, 0.317, None),
    (0.0, 0.026, None),  # 5: stop
    (4.875, 0.603, (1.544, 56)),
    (-1.728, 0.201, None),
    (-16.243, 0.669, (1.544, 56)),
    (-1.355, 0.187, None),
    (-0.564, 0.308, (1.66, 20.4)),  # 10
    (-0.989, 0.09, None),
    (1.399, 1.031, (1.544, 56)),
    (1.756, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (16.644, 5.8538e-02, -1.4722e-02, 3.6619e-03, -5.8089e-04, 4.4394e-05, 0.0),
    2: (-0.66937, -1.2557e-01, 9.0619e-02, -1.6047e-02, -1.3425e-02, 4.2669e-03, 0.0),
    3: (-2.3818, -4.1228e-02, -6.4563e-02, 2.5945e-01, -2.0742e-01, 3.7289e-02, 0.0),
    4: (-1.3393, 1.4691e-01, -1.3857e-01, 2.0076e+00, -4.3882e+00, 5.5418e+00, 0.0),
    6: (-9.3319, -3.1486e-02, 1.9287e-01, -1.1346e+00, 2.483e+00, -2.1585e+00, 0.0),
    7: (-1.0738, -2.016e-01, -9.6846e-02, 5.0528e-02, 1.1139e-01, -3.2041e-01, 0.0),
    8: (-50.231, -2.2278e-01, 2.8997e-01, -8.9989e-01, 1.5697e+00, -1.3123e+00, 4.0299e-01),
    9: (-0.44605, -1.5696e-01, 1.1343e+00, -2.9626e+00, 3.1994e+00, -1.5506e+00, 2.7818e-01),
    10: (-1.0181, 1.2336e+00, -1.182e+00, -9.075e-02, 7.097e-01, -3.939e-01, 7.1517e-02),
    11: (-1.0582, 6.331e-01, -5.0727e-01, 1.8318e-01, -1.2987e-02, -7.7105e-03, 1.3749e-03),
    12: (-0.73258, -2.7993e-01, 1.4646e-01, -6.7544e-02, 1.9228e-02, -2.8303e-03, 1.6408e-04),
    13: (-1.0051, -1.058e-01, 2.7574e-02, -5.7768e-03, 7.3155e-04, -4.8484e-05, 1.2445e-06),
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
