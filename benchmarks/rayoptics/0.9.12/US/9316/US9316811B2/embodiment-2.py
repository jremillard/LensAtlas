"""US9316811B2/embodiment-2: miniature camera lens, 6 elements, 3.14 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.14 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.132, None),  # 1: stop
    (1.468, 0.592, (1.544, 55.9)),
    (-6.064, 0.059, None),
    (-2.501, 0.23, (1.634, 23.8)),
    (-12.233, 0.377, None),  # 5
    (9.276, 0.252, (1.634, 23.8)),
    (12.456, 0.231, None),
    (-2.153, 0.863, (1.544, 55.9)),
    (-0.682, 0.161, None),
    (-8.598, 0.244, (1.555, 36.3)),  # 10
    (0.951, 0.091, None),
    (2.583, 0.25, (1.614, 25.6)),
    (1.884, 0.36, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.234, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.3989, 1.5669e-01, -3.0009e-02, -3.064e-01, 8.1572e-01, -1.0658e+00, 6.237e-01, -2.4369e-01),
    3: (-90.0, 1.8082e-02, 5.1895e-02, -8.6886e-01, 2.2042e+00, -3.0319e+00, 1.8568e+00, -3.4851e-01),
    4: (-42.438, -7.6133e-02, 5.7183e-01, -2.1055e+00, 4.2257e+00, -4.9317e+00, 2.9184e+00, -6.2459e-01),
    5: (-1.0, 1.3488e-01, -4.376e-01, 1.1243e+00, -2.3828e+00, 2.891e+00, -1.8882e+00, 4.2267e-01),
    6: (-59.841, -1.7552e-01, -8.8493e-01, 3.0501e+00, -7.5988e+00, 1.0247e+01, -7.0617e+00, 1.8139e+00),
    7: (53.96, -9.2805e-02, -3.0122e-01, 7.6383e-01, -1.1459e+00, 1.1573e+00, -5.7211e-01, 1.0572e-01),
    8: (-0.79894, 8.1209e-03, 1.5484e-02, 5.9591e-03, 2.6931e-03, 3.7597e-04, 6.9673e-04, 9.427e-04),
    9: (-4.2519, -4.1283e-01, 7.8749e-01, -1.2411e+00, 1.2479e+00, -7.6647e-01, 2.6252e-01, -3.7591e-02),
    10: (-59.525, -2.9036e-01, 4.674e-01, -5.6216e-01, 3.9392e-01, -1.513e-01, 2.96e-02, -2.3067e-03),
    11: (-11.081, -3.6603e-01, 5.3583e-01, -3.9322e-01, 1.5937e-01, -3.6639e-02, 4.407e-03, -2.1298e-04),
    12: (0.0077366, -1.9987e-01, 1.7819e-01, -7.7028e-02, 8.4384e-03, 2.3977e-03, -6.5069e-04, 4.2224e-05),
    13: (-0.36443, -1.0062e-01, -2.4222e-02, 4.9863e-02, -2.8291e-02, 7.2607e-03, -8.5348e-04, 3.625e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
