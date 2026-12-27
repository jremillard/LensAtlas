"""US11112580B2/embodiment-5: miniature camera lens, 8 elements, 6.84 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.84 / 1.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.029, None),  # 1: stop
    (2.839, 1.45, (1.545, 56.1)),
    (17.112, 0.035, None),
    (12.624, 0.32, (1.669, 19.4)),
    (5.47, 0.383, None),  # 5
    (0.0, 0.085, None),
    (7.392, 0.35, (1.669, 19.4)),
    (6.574, 0.152, None),
    (0.0, 0.05, None),
    (221.507, 0.575, (1.544, 56)),  # 10
    (-8.879, 0.136, None),
    (-14.355, 0.399, (1.561, 38.7)),
    (-23.505, 0.576, None),
    (26.399, 0.435, (1.569, 38.8)),
    (4.734, 0.09, None),  # 15
    (2.217, 0.551, (1.547, 51.6)),
    (6.649, 1.019, None),
    (-6.789, 0.535, (1.544, 56)),
    (5.273, 0.45, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0013472, -1.7238e-03, 1.9329e-03, -1.2065e-03, 4.6668e-04, -1.1389e-04, 1.6654e-05, -1.1918e-06, 0.0, 0.0),
    3: (-51.991, -1.6038e-02, 1.4088e-02, -5.7265e-03, 1.1992e-03, -1.2153e-04, 3.8996e-06, 0.0, 0.0, 0.0),
    4: (7.525, -1.9028e-02, 1.4115e-02, -4.5578e-03, 6.1855e-04, 1.606e-05, -5.6998e-06, 0.0, 0.0, 0.0),
    5: (0.36022, -5.9198e-03, 5.4112e-03, -3.0916e-03, 1.7284e-03, -5.7226e-04, 8.6069e-05, 0.0, 0.0, 0.0),
    7: (8.1426, -2.306e-02, -8.0136e-03, 7.1318e-03, -4.6829e-03, 1.4332e-03, -1.5061e-04, 0.0, 0.0, 0.0),
    8: (5.5275, -1.2883e-02, -2.0355e-02, 1.9787e-02, -1.131e-02, 3.2321e-03, -3.7214e-04, 8.9917e-06, 0.0, 0.0),
    10: (0.0, 1.5527e-02, -3.8987e-02, 3.8901e-02, -2.1e-02, 5.9658e-03, -8.2584e-04, 4.3988e-05, 0.0, 0.0),
    11: (-0.45785, 6.6433e-02, -9.9762e-02, 7.2147e-02, -2.9727e-02, 6.9282e-03, -8.5371e-04, 4.381e-05, 0.0, 0.0),
    12: (26.677, 9.0173e-02, -1.1717e-01, 7.1199e-02, -2.4551e-02, 4.5003e-03, -3.6924e-04, 7.5766e-06, 0.0, 0.0),
    13: (59.644, 3.5014e-02, -4.1017e-02, 1.4656e-02, -1.0937e-03, -9.8483e-04, 3.3552e-04, -4.1007e-05, 1.7591e-06, 0.0),
    14: (0.0, 2.2621e-02, -2.0224e-02, 7.2844e-03, -2.1511e-03, 4.1899e-04, -5.7559e-05, 5.0281e-06, -1.8752e-07, 0.0),
    15: (-45.42, -2.6515e-02, 3.611e-03, -8.0941e-04, -7.5198e-05, 6.4382e-05, -1.309e-05, 1.6645e-06, -1.2877e-07, 4.2058e-09),
    16: (-1.0, -6.4412e-02, 1.9742e-02, -1.0017e-02, 2.4873e-03, -2.6609e-04, 1.9278e-06, 2.0738e-06, -1.6624e-07, 4.0632e-09),
    17: (0.0, 2.8901e-02, -1.9417e-02, 2.7569e-03, 1.9552e-04, -1.2442e-04, 1.891e-05, -1.438e-06, 5.6012e-08, -8.8941e-10),
    18: (0.0, -5.0633e-02, 1.2483e-02, -1.9279e-03, 2.205e-04, -1.7024e-05, 8.2161e-07, -2.2914e-08, 3.1676e-10, -1.3905e-12),
    19: (-2.244, -5.0491e-02, 1.1482e-02, -1.9842e-03, 2.2972e-04, -1.6126e-05, 6.1816e-07, -9.7751e-09, -4.9733e-11, 2.3607e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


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
