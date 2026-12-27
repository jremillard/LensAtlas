"""US10185125B2/embodiment-11: miniature camera lens, 5 elements, 3.1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.5, 0.634, (1.545, 56.1)),
    (3.561, 0.131, None),
    (6.044, 0.433, (1.545, 56.1)),
    (-3.006, 0.057, None),  # 5
    (-3.35, 0.277, (1.671, 19.3)),
    (20.133, -0.043, None),
    (0.0, 0.282, None),
    (-100.728, 0.732, (1.671, 19.3)),
    (-1.514, 0.209, None),  # 10
    (10.789, 0.329, (1.65, 21.5)),
    (0.975, 0.6, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.169, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.627, -1.1278e-01, 1.094e-01, -8.5704e-01, 1.6367e+00, -1.7919e+00, 5.6622e-01, 0.0),
    3: (-2.8496, -1.2226e-01, -2.5454e-01, 7.9442e-02, -4.2789e-01, 7.391e-01, 0.0, 0.0),
    4: (-0.000004985, -1.5592e-01, -3.8212e-01, 6.9917e-01, -3.1224e+00, 6.2153e+00, -3.5433e+00, 0.0),
    5: (1.3038, -7.6682e-01, 2.5487e+00, -5.0747e+00, 4.8374e+00, -1.8313e+00, 0.0, 0.0),
    6: (12.09, -1.0242e+00, 4.049e+00, -8.4335e+00, 1.0424e+01, -8.5557e+00, 3.6499e+00, 0.0),
    7: (-36.637, -5.2542e-01, 1.3223e+00, -2.0652e+00, 1.808e+00, -1.2168e+00, 4.6682e-01, 0.0),
    9: (-59.003, -9.2271e-02, -1.8533e-01, -1.3845e-01, 1.2442e+00, -2.7756e+00, 2.732e+00, -1.3054e+00),
    10: (-5.5101, 8.5484e-02, -6.9916e-01, 1.2157e+00, -1.5057e+00, 1.3402e+00, -7.4017e-01, 1.7625e-01),
    11: (-68.081, -5.5127e-01, 7.6653e-02, -2.5579e-01, 1.0503e+00, -1.1922e+00, 5.6476e-01, -9.6746e-02),
    12: (-5.8795, -3.3875e-01, 2.5677e-01, -1.2188e-01, 3.6024e-02, -6.3679e-03, 5.8239e-04, -1.7861e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
