"""US11099359B2/embodiment-2: miniature camera lens, 5 elements, 3.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3845, None),  # 1: stop
    (1.7199, 0.9166, (1.546, 54.11)),
    (18.4734, 0.0416, None),
    (92.0487, 0.212, (1.666, 20.37)),
    (5.9214, 0.3439, None),  # 5
    (12.1178, 0.4076, (1.666, 20.37)),
    (12.1737, 0.2574, None),
    (-3.8247, 0.6285, (1.546, 54.11)),
    (-1.5596, 0.0358, None),
    (0.0, 0.391, (1.666, 20.37)),  # 10
    (0.0, 0.2377, None),
    (3.3933, 0.402, (1.546, 54.11)),
    (1.1681, 0.4816, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.4244, None),  # 15
    (0.0, -0.024618, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.988, 4.0012e-03, 8.5738e-02, -2.4106e-01, 3.876e-01, -3.7515e-01, 2.0884e-01, -6.3267e-02, 7.8722e-03, 0.0),
    3: (-0.6, -1.265e-01, -2.3802e-03, 7.2335e-01, -1.8228e+00, 2.1473e+00, -1.376e+00, 4.625e-01, -6.3889e-02, 0.0),
    4: (-0.6, -1.2734e-01, 2.0646e-01, 3.5885e-01, -1.3137e+00, 1.5957e+00, -8.9817e-01, 2.0158e-01, 0.0, 0.0),
    5: (-4.1856, -2.8717e-02, 4.9121e-02, 6.0541e-01, -2.2175e+00, 3.8457e+00, -3.7099e+00, 1.908e+00, -4.0238e-01, 0.0),
    6: (-5.9821, -1.5677e-01, 1.5709e-01, -6.8885e-01, 1.3615e+00, -1.5674e+00, 9.3289e-01, -2.2023e-01, 0.0, 0.0),
    7: (-0.6015, -1.2834e-01, 1.9532e-01, -5.4192e-01, 7.9198e-01, -7.4063e-01, 4.6208e-01, -1.7303e-01, 2.9997e-02, 0.0),
    8: (-2.5385, -1.0256e-01, 2.8334e-01, -3.5519e-01, 7.4839e-02, 2.1725e-01, -1.9344e-01, 6.1938e-02, -6.9382e-03, 0.0),
    9: (-0.9969, 9.8183e-02, -3.609e-01, 6.6918e-01, -7.4089e-01, 4.8826e-01, -1.7844e-01, 3.273e-02, -2.3012e-03, 0.0),
    10: (-6.0, 3.3802e-01, -8.1036e-01, 1.0379e+00, -9.4798e-01, 6.0679e-01, -2.6836e-01, 7.7856e-02, -1.3091e-02, 9.5028e-04),
    11: (-6.0, 3.7647e-01, -7.2619e-01, 7.2577e-01, -4.8299e-01, 2.157e-01, -6.3067e-03, 1.151e-02, -1.184e-03, 5.2209e-05),
    12: (-1.0702, -2.5639e-01, 4.2016e-02, 8.613e-03, 1.9853e-02, -1.9198e-02, 6.8402e-03, -1.2341e-03, 1.1352e-04, -4.2506e-06),
    13: (-5.435, -1.9045e-01, 1.1769e-01, -6.5288e-02, 3.0625e-02, -1.0126e-02, 2.1567e-03, -2.806e-04, 2.028e-05, -6.2318e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 12}  # number: front surface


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
