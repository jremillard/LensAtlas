"""US10241298B1/embodiment-1: miniature camera lens, 7 elements, 3.888 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.888 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.12, None),  # 1: stop
    (-5.898, 0.262, (1.6613, 20.37)),
    (-7.77, 0.025, None),
    (2.141, 0.58, (1.5352, 56.09)),
    (-12.664, 0.731, None),  # 5
    (-8.72, 0.207, (1.8211, 24.06)),
    (29.757, 0.174, None),
    (-4.028, 0.269, (2.0018, 19.32)),
    (-4.693, 0.154, None),
    (-3.387, 0.692, (1.5352, 56.09)),  # 10
    (-1.007, 0.035, None),
    (13.497, 0.505, (1.5352, 56.09)),
    (4.272, 0.045, None),
    (2.137, 0.33, (1.6613, 20.37)),
    (1.021, 0.794, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.4226e-03, 4.1332e-02, -9.2747e-03, -7.4382e-02, 4.9393e-02, 1.8929e-02, -1.6959e-02),
    3: (0.73286, 9.1294e-02, -7.2913e-02, 5.0143e-02, -3.4029e-02, -7.0038e-02, 1.0637e-01, -3.3721e-02),
    4: (1.7375, 8.6197e-02, -1.1147e-01, 6.4725e-02, 2.2899e-02, -7.9998e-02, 3.8869e-02, 4.9434e-03),
    5: (25.187, -1.438e-02, 9.7456e-02, -1.3734e-01, 1.6529e-01, 1.6539e-03, -1.9801e-01, 1.2748e-01),
    6: (17.503, -6.8616e-02, 5.3226e-02, -5.175e-02, 1.9144e-02, -4.0631e-03, -7.2337e-03, 7.9023e-03),
    7: (-433.46, -1.5563e-02, 4.7382e-02, -3.7466e-02, -4.2036e-03, 7.2266e-04, -2.0412e-04, -3.0662e-03),
    8: (3.7467, 3.2119e-03, 3.3671e-02, 3.9598e-02, -1.4816e-02, -1.1612e-02, -5.4386e-04, -2.2174e-04),
    9: (-4.3689, -6.5175e-02, 5.4682e-02, -9.3522e-03, 1.7305e-02, 3.6497e-03, -6.4372e-03, 2.9803e-05),
    10: (0.58802, -7.0936e-03, 2.151e-02, 1.2066e-03, -2.4283e-03, -6.8719e-04, 1.7819e-04, -4.1701e-05),
    11: (-3.3346, -3.3615e-02, 3.4397e-02, -6.5525e-03, -4.0018e-04, -1.7813e-04, 1.6861e-06, -9.6977e-07),
    12: (0.0, -1.827e-02, 2.7924e-03, -2.6011e-04, -1.2453e-04, 2.7426e-05, -1.1771e-06, -5.6472e-08),
    13: (-7.1636, -2.023e-02, -1.3546e-03, 3.3164e-04, -1.4974e-04, 1.3099e-05, 1.2729e-07, -6.5944e-08),
    14: (-3.7086, -4.0235e-02, 4.0118e-03, -1.9754e-04, 1.2742e-05, 2.4404e-06, -2.4318e-07, -1.0557e-08),
    15: (-4.732, -2.7965e-02, 3.3915e-03, -1.0938e-04, -5.9158e-06, 9.9135e-07, -8.1864e-08, -2.0907e-09),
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
