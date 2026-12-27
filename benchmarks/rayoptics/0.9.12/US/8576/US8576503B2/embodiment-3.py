"""US8576503B2/embodiment-3: miniature camera lens, 4 elements, 3.32 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.32 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.22411, 0.499, (1.535, 56.3)),  # 1
    (7.4471, 0.041, None),
    (0.0, 0.251, None),  # 3: stop
    (-8.5942, 0.292, (1.634, 23.8)),
    (5.4326, 0.337, None),  # 5
    (-1.30178, 0.34, (1.634, 23.8)),
    (-2.29555, 0.075, None),
    (1.01529, 0.747, (1.535, 56.3)),
    (1.57535, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.63, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.716264, 7.28466e-02, -1.55769e-01, 6.2172e-01, -8.63411e-01, -1.19681e-03),
    2: (-1.0, -3.36086e-02, -5.08219e-02, -5.13164e-01, 4.44357e-01, -9.86714e-07),
    4: (-109.884, -7.32347e-02, -7.50199e-01, 1.33756e+00, -1.05866e+00, -1.01429e-06),
    5: (5.0, 1.63256e-01, -6.47555e-01, 8.814e-01, -6.00338e-01, 4.16787e-01),
    6: (-18.9192, -2.47703e-02, -2.92997e-02, 2.01168e-02, -2.25189e-01, -1.14142e-01),
    7: (2.8167, -2.05671e-01, 4.70564e-01, -3.2291e-01, 8.04884e-02, 2.37546e-02),
    8: (-8.84601, -2.38339e-01, 1.44734e-01, -3.6611e-02, 3.49936e-03, 0.0),
    9: (-4.62311, -1.82868e-01, 8.21792e-02, -2.9557e-02, 5.84724e-03, -4.64142e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
