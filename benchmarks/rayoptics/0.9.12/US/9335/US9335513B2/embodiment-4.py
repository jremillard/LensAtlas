"""US9335513B2/embodiment-4: miniature camera lens, 7 elements, 4.61 mm, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.61 / 7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.1144, 2.062, (1.535, 56.3)),  # 1
    (2.00361, 1.387, None),
    (3.447928, 0.7, (1.65, 21.4)),
    (2.471691, 0.828, None),
    (15.88821, 1.027, (1.535, 56.3)),  # 5
    (-7.75702, 0.113, None),
    (0.0, 0.106, None),  # 7: stop
    (30.183699, 0.751, (1.544, 55.9)),
    (3.686878, 0.22, None),
    (2.383992, 1.191, (1.544, 55.9)),  # 10
    (-8.966837, 0.15, None),
    (8.697503, 0.6, (1.65, 21.4)),
    (1.934436, 0.878, None),
    (1.032642, 1.487, (1.544, 55.9)),
    (1.566092, 0.55, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.891, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.790085, 9.9746e-03, 1.45115e-03, -3.95396e-04, 1.91805e-05, 0.0),
    2: (-1.390841, 1.23594e-01, -2.68205e-02, 2.11932e-03, -9.92264e-05, 0.0),
    3: (-6.24394, 4.83278e-03, 2.90062e-05, 3.19915e-04, 0.0, 0.0),
    4: (-21.0, -1.42084e-02, 7.11017e-03, 1.20479e-03, 0.0, 0.0),
    5: (-51.0, -1.01915e-01, 5.6864e-02, 2.93392e-02, -8.88621e-02, 0.0),
    6: (16.5058, -2.8276e-01, 4.00305e-01, -2.0084e+00, 3.45595e+00, 0.0),
    8: (49.0, -2.20498e-01, -2.87048e+00, 2.30204e+01, -6.25899e+01, 0.0),
    9: (9.569, -3.19178e-01, -9.95448e-02, 1.54264e-01, -9.90086e-02, 0.0),
    10: (-10.02403, -6.3924e-02, -3.73047e-02, -4.14431e-02, -5.11708e-04, 0.0),
    11: (35.5937, -5.73492e-02, 1.84512e-02, -1.16057e-02, -2.07175e-05, 0.0),
    12: (-41.0132, -8.73835e-02, -3.05189e-03, 1.71439e-03, 0.0, 0.0),
    13: (-32.1504, -4.29192e-02, 1.4561e-03, 1.73462e-04, 0.0, 0.0),
    14: (-5.38686, -5.40488e-04, -2.04179e-03, 4.39949e-04, -3.72317e-06, -3.54629e-06),
    15: (-50.1761, -2.33126e-02, 2.742e-03, 1.08498e-04, -3.43193e-05, 7.68676e-07),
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
