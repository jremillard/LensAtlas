"""US9435985B2/embodiment-4: wide-angle lens, 5 elements, 2.61 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.61 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.301, 0.3, (1.544, 55.9)),  # 1
    (3.434, 0.708, None),
    (0.0, 0.036, None),  # 3: stop
    (4.251, 0.552, (1.544, 55.9)),
    (-2.058, 0.39, None),  # 5
    (-1.442, 0.25, (1.639, 23.5)),
    (-11.298, 0.046, None),
    (-6.543, 1.114, (1.544, 55.9)),
    (-0.742, 0.035, None),
    (1.925, 0.555, (1.544, 55.9)),  # 10
    (0.637, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.9085, 7.5263e-02, -3.3172e-02, -2.006e-02, 5.3138e-02, -4.6705e-02, 1.1954e-02, 0.0),
    2: (-84.208, 3.1033e-01, -5.7483e-01, 8.3829e-01, -8.0969e-01, 3.8528e-01, -6.9581e-02, 0.0),
    4: (-90.0, -2.3441e-02, -3.3015e-01, -1.068e+00, 2.4525e+00, -7.1247e+00, 0.0, 0.0),
    5: (2.8391, -2.8323e-01, 1.6384e-01, -1.9718e+00, 4.3545e+00, -4.8141e+00, 0.0, 0.0),
    6: (-2.4884, -6.4052e-01, 2.1203e-01, 4.0849e-02, 2.0864e-01, -2.352e-02, 0.0, 0.0),
    7: (-68.86, -2.6123e-01, 3.768e-02, 3.2942e-01, -3.2749e-01, 9.2836e-02, 0.0, 0.0),
    8: (23.235, 8.3204e-02, -4.582e-01, 9.2314e-01, -1.0429e+00, 7.2681e-01, -2.9618e-01, 5.4493e-02),
    9: (-2.1563, -9.3375e-02, 5.0599e-02, -3.2595e-02, 3.6349e-03, 1.7583e-02, -5.6433e-03, 0.0),
    10: (-33.966, -7.4122e-03, -4.973e-02, 3.6601e-02, -1.2392e-02, 2.3143e-03, -2.3055e-04, 9.5769e-06),
    11: (-4.2058, -5.9667e-02, 2.1085e-02, -6.0918e-03, 1.1382e-03, -1.2791e-04, 7.7661e-06, -2.0584e-07),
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
