"""US10175456B2/embodiment-6: miniature camera lens, 6 elements, 4.61 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.61 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.285, 0.506, (1.545, 56)),  # 1
    (-31.909, 0.052, None),
    (-4.152, 0.22, (1.66, 20.4)),
    (-14.528, 0.03, None),
    (3.059, 0.496, (1.544, 55.9)),  # 5
    (11.462, 0.276, None),
    (0.0, 0.73, None),  # 7: stop
    (-3.748, 0.392, (1.544, 55.9)),
    (-2.105, 0.304, None),
    (-3.306, 0.418, (1.66, 20.4)),  # 10
    (-3.407, 0.209, None),
    (-1.722, 0.471, (1.544, 55.9)),
    (12.552, 0.373, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.336, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.218, 2.4076e-02, -1.5399e-02, -1.2409e-02, 7.8124e-03, -1.2255e-03, 0.0, 0.0),
    2: (-90.0, 2.485e-02, 2.0322e-02, -3.4742e-02, 1.4619e-02, -2.1076e-03, 0.0, 0.0),
    3: (-29.459, 7.4543e-02, 2.1409e-02, -2.6545e-02, 8.5262e-03, -6.042e-04, 0.0, 0.0),
    4: (63.493, 1.006e-01, 9.873e-02, -1.153e-01, 5.0716e-02, -5.7823e-03, 0.0, 0.0),
    5: (3.274, 6.1156e-03, 2.0961e-01, -2.4089e-01, 1.4094e-01, -3.3311e-02, 0.0, 0.0),
    6: (82.506, -2.4858e-02, 2.1511e-02, -2.0973e-02, 1.3501e-02, -7.2255e-03, 0.0, 0.0),
    8: (12.939, -7.2727e-02, -3.6016e-03, 3.5065e-02, -4.0764e-01, 5.3753e-01, -2.3233e-01, 0.0),
    9: (-5.5929, -1.1794e-01, -1.22e-02, 1.176e-01, -3.2232e-01, 2.7543e-01, -7.2952e-02, 2.8798e-05),
    10: (3.9602, -6.0801e-02, 6.5332e-02, -9.5047e-02, -2.2629e-03, 1.4124e-02, -2.3147e-03, 0.0),
    11: (-0.017467, -4.9286e-02, 4.719e-02, -4.8087e-02, 1.245e-02, -1.3432e-05, -1.8602e-04, 0.0),
    12: (-3.0508, -1.778e-01, 7.3597e-02, 1.9986e-02, -2.0304e-02, 5.4648e-03, -6.4691e-04, 0.0),
    13: (-0.042505, -1.2565e-01, 6.4571e-02, -3.0434e-02, 1.0905e-02, -2.5425e-03, 3.2777e-04, -1.7889e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
