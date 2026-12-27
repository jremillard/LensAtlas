"""US8089698B1/embodiment-2: wide-angle lens, 4 elements, 0.69 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.69 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.7536, 2.284, (1.53, 55.8)),  # 1
    (0.67603, 1.553, None),
    (1.81783, 2.5, (1.634, 23.8)),
    (9.0386, 0.218, None),
    (0.0, 0.111, None),  # 5: stop
    (4.4105, 0.951, (1.514, 56.8)),
    (-1.56977, 0.165, None),
    (-13.5704, 1.118, (1.514, 56.8)),
    (-0.98887, 0.354, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.32473, -8.67784e-04, 8.69219e-06, 4.97169e-08, -1.41011e-09),
    2: (-0.915443, -1.9097e-02, -9.97416e-03, 1.56406e-03, -6.3519e-04),
    3: (-0.418775, 9.08922e-03, -3.61531e-03, 1.21231e-03, -1.4654e-04),
    4: (5.0, 8.74404e-02, -1.47981e-02, -1.92328e-02, 8.8719e-02),
    6: (4.14588, -1.4276e-02, 4.60424e-02, -6.39053e-02, 2.96453e-02),
    7: (-0.165566, 1.42352e-01, -3.04679e-01, 1.86984e-01, -2.97659e-02),
    8: (-1.0, 5.70977e-02, -1.47259e-01, 4.00825e-02, -1.55294e-02),
    9: (-0.648809, 1.84832e-01, 1.16912e-02, -4.07328e-02, 1.22181e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
