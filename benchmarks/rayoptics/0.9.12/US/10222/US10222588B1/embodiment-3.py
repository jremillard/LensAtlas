"""US10222588B1/embodiment-3: miniature camera lens, 7 elements, 4.056 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.056 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (4.153, 0.18, (1.7225, 29.23)),
    (1.78, 0.102, None),
    (2.496, 0.798, (1.5445, 55.99)),
    (-10.289, 0.03, None),  # 5
    (2.7, 0.318, (1.6713, 19.24)),
    (3.157, 0.515, None),
    (9.856, 0.465, (1.6713, 19.24)),
    (4.377, 0.26, None),
    (-21.814, 1.049, (1.5352, 56.12)),  # 10
    (-1.092, 0.02, None),
    (7.211, 0.519, (1.7, 54)),
    (5.231, 0.1, None),
    (4.75, 0.364, (1.5352, 56.12)),
    (1.2, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.848, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-11.182, -3.0617e-02, 5.8715e-03, 1.5586e-02, 1.0091e-03, -1.0456e-02, 5.2544e-03),
    3: (-2.4037, -1.6965e-02, 5.6386e-03, 1.3078e-02, 7.2853e-03, -9.8778e-03, 7.2062e-03),
    4: (-2.6885, -1.7267e-02, -4.1234e-02, -1.9708e-02, 7.8076e-03, 1.5841e-02, -2.4902e-02),
    5: (74.132, -6.5918e-02, -1.9074e-02, -1.0554e-02, 2.0212e-03, 4.1735e-03, -2.9608e-03),
    6: (0.0, -5.4877e-03, 4.6212e-03, 1.8346e-03, -5.1688e-03, 6.9917e-04, 7.297e-04),
    7: (0.0, 1.396e-03, 7.0744e-03, 3.8033e-03, -1.2936e-03, -4.3633e-03, 1.4417e-04),
    8: (-7.5333, -1.1213e-01, -1.2613e-02, -8.2076e-03, 9.0521e-03, 6.4777e-03, 6.1286e-04),
    9: (7.3233, -7.1716e-02, -2.965e-03, -5.3523e-04, -1.3422e-03, 1.6838e-04, 0.0),
    10: (-52.798, 2.7269e-03, 1.5047e-02, -8.4676e-03, -4.882e-05, 4.3981e-04, 0.0),
    11: (-3.0336, -6.8034e-02, 1.6601e-02, -1.5942e-03, 1.023e-03, 0.0, 0.0),
    12: (6.5263, -1.8104e-02, 2.2929e-03, 1.3835e-04, -4.9246e-05, 0.0, 0.0),
    13: (-1.6684, -2.4386e-03, -2.918e-04, -6.2859e-05, -1.2553e-05, 0.0, 0.0),
    14: (-1.3945, -4.1489e-04, -2.3426e-04, -2.02e-05, -2.1476e-06, 0.0, 0.0),
    15: (-5.0398, -6.9526e-03, 2.2304e-03, -2.006e-04, 1.2989e-05, 0.0, 0.0),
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
