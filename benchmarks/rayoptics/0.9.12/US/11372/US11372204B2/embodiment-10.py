"""US11372204B2/embodiment-10: miniature camera lens, 6 elements, 5.93 mm, f/2.42. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.93 / 2.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.507, None),  # 1: stop
    (1.576, 0.819, (1.545, 56.1)),
    (48.95, 0.063, None),
    (7.928, 0.21, (1.669, 19.5)),
    (2.729, 0.404, None),  # 5
    (0.0, 0.332, None),
    (9.016, 0.289, (1.614, 26)),
    (7.417, 0.094, None),
    (0.0, 0.283, None),
    (-8.434, 0.312, (1.669, 19.5)),  # 10
    (-4.558, 0.037, None),
    (-4.472, 0.25, (1.544, 56)),
    (120.539, 1.034, None),
    (-4.036, 0.438, (1.534, 55.9)),
    (-33.233, 0.2, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.514, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.61587, 8.7832e-03, 1.5396e-02, -3.3636e-02, 4.4192e-02, -3.5104e-02, 1.3537e-02, -2.5709e-03, 0.0, 0.0),
    3: (0.0, -1.7324e-02, 1.4293e-01, -3.2052e-01, 3.1904e-01, -1.7591e-01, 5.2703e-02, -7.0781e-03, 0.0, 0.0),
    4: (10.58, 2.7601e-02, 1.8927e-01, -3.9898e-01, 3.3405e-01, -1.1768e-01, 1.397e-02, 0.0, 0.0, 0.0),
    5: (-35.823, 2.8511e-01, -2.6889e-01, 4.903e-01, -7.1378e-01, 6.0796e-01, -1.9977e-01, 0.0, 0.0, 0.0),
    7: (-86.798, 2.6972e-02, 9.8922e-02, 6.0609e-03, -3.9805e-02, 6.8984e-03, 3.9364e-02, 0.0, 0.0, 0.0),
    8: (0.0, -7.6178e-02, 1.6273e-01, -1.9093e-01, 4.1251e-01, -5.5276e-01, 2.956e-01, 0.0, 0.0, 0.0),
    10: (0.0, -2.2528e-01, -2.5074e-01, 5.6974e-01, -8.8549e-01, 9.7639e-01, -1.1174e+00, 6.1276e-01, 0.0, 0.0),
    11: (-38.778, -1.1284e-01, -1.2537e+00, 4.5969e+00, -7.9565e+00, 7.4001e+00, -3.6829e+00, 7.9894e-01, 0.0, 0.0),
    12: (0.45669, -1.4494e-02, -1.2908e+00, 5.1854e+00, -9.2551e+00, 8.5952e+00, -4.1317e+00, 8.1227e-01, 0.0, 0.0),
    13: (0.0, -8.9235e-02, 1.5938e-01, -1.3671e-01, 4.7674e-02, -4.0466e-03, -2.0747e-03, 4.1943e-04, 0.0, 0.0),
    14: (-3.7736, -1.3975e-01, 1.9169e-01, -1.6787e-01, 1.0691e-01, -4.5116e-02, 1.2207e-02, -2.0506e-03, 1.9606e-04, -8.1997e-06),
    15: (-5.7028, -1.59e-01, 1.6732e-01, -1.299e-01, 7.165e-02, -2.7818e-02, 7.4722e-03, -1.3061e-03, 1.3184e-04, -5.7789e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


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
