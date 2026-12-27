"""US8810921B1/embodiment-6: miniature camera lens, 5 elements, 3.38 mm, f/2.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.38 / 2.36

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (1.929, 0.296, (1.514, 56.8)),
    (2.521, 0.077, None),
    (2.708, 0.379, (1.544, 55.9)),
    (28.533, 0.293, None),  # 5
    (-6.29, 0.337, (1.633, 23.4)),
    (7.126, 0.133, None),
    (-7.577, 0.843, (1.514, 56.8)),
    (-1.253, 0.592, None),
    (1.269, 0.4, (1.514, 56.8)),  # 10
    (0.742, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.5156, 1.0697e-01, 7.8741e-02, -6.013e-01, 1.5363e+00, -2.1124e+00, 1.5344e+00, -5.5299e-01),
    3: (-10.693, -3.2364e-02, -6.1028e-02, 3.131e-01, -9.3382e-01, 8.8371e-01, -2.9896e-01, -1.045e-01),
    4: (-7.5966, -1.2205e-01, -7.1201e-02, 1.8983e-01, -8.0438e-01, 7.4656e-01, -3.4389e-01, 2.142e-01),
    5: (43.846, -1.8418e-01, -8.777e-02, 8.8923e-02, -4.0714e-01, 5.6477e-01, -2.1888e-01, 6.2591e-02),
    6: (17.476, -2.9925e-01, -1.9139e-01, 4.4511e-01, -6.9838e-01, 1.1314e+00, -8.2452e-01, 2.0061e-01),
    7: (-1.0, -1.8561e-01, 2.353e-01, -5.3613e-01, 7.1665e-01, -4.5672e-01, 1.1016e-01, 6.7372e-04),
    8: (-20.0, -3.1201e-02, 3.8642e-01, -9.1264e-01, 1.0397e+00, -6.3023e-01, 1.9133e-01, -2.1824e-02),
    9: (-1.2515, -6.3087e-02, 1.0839e-01, -6.8973e-02, 1.316e-02, 1.7293e-02, -8.8514e-03, 1.2071e-03),
    10: (-7.5583, -1.7158e-01, 6.4047e-02, -2.0203e-02, 4.5454e-03, -7.8965e-04, 7.741e-05, -2.8431e-06),
    11: (-3.1794, -1.1868e-01, 5.4197e-02, -1.8574e-02, 4.1171e-03, -5.7695e-04, 4.413e-05, -1.3284e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
