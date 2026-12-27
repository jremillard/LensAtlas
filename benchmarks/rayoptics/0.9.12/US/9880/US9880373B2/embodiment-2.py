"""US9880373B2/embodiment-2: miniature camera lens, 5 elements, 5.99 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.99 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.611, 1.098, (1.515, 56.5)),  # 1
    (-29.842, 0.0, None),
    (0.0, 0.253, None),  # 3: stop
    (-4.909, 0.24, (1.66, 20.4)),
    (0.0, 0.135, None),  # 5
    (-5.406, 0.32, (1.66, 20.4)),
    (-8.069, 0.806, None),
    (-8.415, 1.135, (1.544, 56)),
    (4.039, 0.196, None),
    (6.153, 0.731, (1.66, 20.4)),  # 10
    (12.452, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.573, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.5987, 4.4978e-02, -2.8449e-04, 4.9676e-03, -3.0291e-03, 2.1836e-04, 0.0, 0.0),
    2: (10.0, 1.9102e-02, -2.935e-02, 1.208e-02, -1.1846e-02, 1.1314e-02, 0.0, 0.0),
    4: (-25.931, 4.9028e-02, -2.78e-01, 5.4089e-01, -7.4438e-01, 6.7813e-01, -2.6045e-01, 0.0),
    5: (0.0, 2.2939e-02, -4.2737e-01, 2.5999e-01, 3.8712e-01, -5.2948e-01, 1.6669e-01, 0.0),
    6: (0.00000000000000018992, -1.7172e-02, 3.9204e-02, -1.3322e+00, 3.5906e+00, -3.7789e+00, 1.4062e+00, 1.8509e-08),
    7: (-1.0, 8.0921e-02, 4.9947e-02, -2.2926e-01, 7.2112e-01, -7.8578e-01, 2.8943e-01, -5.8601e-07),
    8: (0.83103, -2.9569e-02, -2.1878e-02, 2.3826e-02, -1.2924e-02, 5.0207e-03, -7.7064e-04, 8.003e-06),
    9: (-31.636, 3.262e-02, -5.1966e-02, 2.8496e-02, -9.2634e-03, 1.7871e-03, -1.8903e-04, 8.3346e-06),
    10: (-1.3963, -1.0473e-02, -2.6951e-02, 1.6894e-02, -4.8098e-03, 7.4907e-04, -6.1182e-05, 1.9543e-06),
    11: (0.000000030395, -1.7398e-02, -1.5236e-02, 8.33e-03, -1.9567e-03, 2.6014e-04, -1.9291e-05, 6.0075e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
