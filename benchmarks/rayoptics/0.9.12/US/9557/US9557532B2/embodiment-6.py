"""US9557532B2/embodiment-6: miniature camera lens, 6 elements, 5.42 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.42 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.474, None),  # 1: stop
    (2.022, 0.598, (1.566, 71.2)),
    (4.904, 0.141, None),
    (2.648, 0.26, (1.64, 23.3)),
    (2.149, 0.433, None),  # 5
    (7.184, 0.441, (1.535, 55.7)),
    (4.851, 0.239, None),
    (4.486, 0.338, (1.535, 55.7)),
    (31.716, 0.531, None),
    (-2.105, 0.5, (1.64, 23.3)),  # 10
    (-2.417, 0.219, None),
    (1.647, 0.6, (1.535, 55.7)),
    (1.318, 0.945, None),
    (0.0, 0.284, (1.517, 64.2)),
    (0.0, 0.755, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19454, -4.0201e-03, 6.69e-03, -1.7924e-03, -4.6755e-03, 3.2793e-03, -7.9282e-04, 0.0),
    3: (-34.365, -4.0799e-02, 3.004e-02, -1.2383e-02, -6.2176e-04, 2.0248e-03, -4.4647e-04, 0.0),
    4: (-18.018, -3.8771e-02, 1.7196e-02, 8.7396e-03, -7.2057e-03, 2.4097e-03, -1.6102e-04, 0.0),
    5: (-7.3684, -4.1195e-04, 1.5929e-02, 1.6057e-02, -1.3652e-02, 5.2244e-03, -4.9035e-04, 0.0),
    6: (-90.0, -2.6124e-02, 8.9167e-03, -2.3954e-03, 2.9599e-04, 3.4786e-04, 0.0, 0.0),
    7: (-55.666, -4.7494e-02, -3.0196e-03, 1.8307e-03, -3.6699e-03, 5.2309e-04, 0.0, 0.0),
    8: (-36.915, -5.1583e-02, -1.0515e-02, -3.6353e-03, -3.3355e-03, 1.0393e-03, 1.4469e-03, -7.7574e-04),
    9: (-90.0, -3.5092e-02, -1.3584e-02, 2.6359e-03, 2.2706e-03, -1.9039e-04, -6.1503e-05, 0.0),
    10: (-16.191, -3.9013e-02, -1.2535e-02, 1.1399e-02, -2.7566e-03, 2.8199e-04, 6.5687e-05, -5.1286e-05),
    11: (-0.23127, 2.9613e-02, -1.4666e-02, 3.4141e-03, 8.3556e-04, -1.2978e-04, -7.5953e-05, 1.2138e-05),
    12: (-8.3127, -8.1337e-02, 2.0604e-02, -7.9195e-03, 2.6e-03, -4.519e-04, 3.8352e-05, -1.2725e-06),
    13: (-5.3148, -4.853e-02, 9.1282e-03, -1.8756e-03, 2.9931e-04, -3.2573e-05, 2.0058e-06, -5.1547e-08),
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
