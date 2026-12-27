"""US9235031B2/embodiment-7: wide-angle lens, 5 elements, 2.06 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.06 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.2707, 0.29, (1.544, 56.5)),  # 1
    (2.6757, 0.37, None),
    (0.0, 0.07, None),  # 3: stop
    (4.52, 0.75, (1.515, 57)),
    (-6.2701, 0.05, None),  # 5
    (7.0073, 0.25, (1.632, 23)),
    (15.3487, 0.18, None),
    (-3.5694, 1.03, (1.544, 56.5)),
    (-0.73, 0.03, None),
    (1.6247, 0.44, (1.632, 23)),  # 10
    (0.6828, 0.48, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (26.773, 2.761e-01, -1.5261e-01, 1.2659e-01, -1.4026e-02, 4.8691e-02, -5.6987e-03),
    2: (4.3202, 5.1701e-01, -4.5839e-01, 8.6106e-01, 7.313e-01, -5.4383e-02, 6.3247e-05),
    4: (-13.068, 1.4225e-02, -1.518e-01, -1.3669e-01, -2.8433e-01, 3.7777e-02, -8.4197e-03),
    5: (30.0, -8.3353e-01, 2.7154e-01, 2.4168e-01, -4.8354e-01, -8.3793e-02, -4.0316e-03),
    6: (-30.0, -7.0053e-01, -1.1456e-02, -3.3526e-02, 3.6172e-01, 8.8045e-02, -4.1894e-03),
    7: (19.739, -3.3739e-02, -8.8719e-02, 6.8602e-02, -3.5839e-02, 3.5326e-03, 3.183e-03),
    8: (10.006, 1.2253e-02, 2.4642e-01, -1.8601e-01, -2.1682e-01, 3.4664e-01, -1.4195e-01),
    9: (-2.8067, -2.0022e-01, 8.3505e-02, -4.5008e-02, 9.7107e-03, 1.0935e-02, -7.0892e-03),
    10: (-1.1289, -1.9918e-01, 4.3709e-02, -1.1233e-02, 1.0411e-03, 2.6616e-05, -4.3396e-06),
    11: (-3.3277, -9.2273e-02, 2.6556e-02, -6.2148e-03, 8.4943e-04, -6.25e-05, 1.3911e-06),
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
