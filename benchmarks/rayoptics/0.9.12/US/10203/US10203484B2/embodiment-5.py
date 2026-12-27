"""US10203484B2/embodiment-5: miniature camera lens, 6 elements, 3.127 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.127 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.52959102, 5.0, (1.642, 47.71)),  # 1
    (3.656930247, 3.206, None),
    (-19.03679349, 4.722, (2.002, 21.75)),
    (-8.777441966, 0.491, None),
    (-6.302756358, 5.0, (1.599, 63.03)),  # 5
    (-6.357767215, 0.573, None),
    (0.0, 0.11, None),  # 7: stop
    (6.553909147, 2.213, (1.609, 61.98)),
    (-8.370818948, 0.05, None),
    (-309.8312771, 1.494, (2.003, 19.32)),  # 10
    (5.79800065, 0.361, None),
    (5.438259454, 5.0, (1.626, 58.42)),
    (82.45234349, 0.409, None),
    (0.0, 1.0, (1.517, 64.13)),
    (0.0, 1.213, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -9.044622e-06, 0.0),
    2: (0.0, 3.330375e-04, 0.0),
    3: (0.05145221, 8.977547e-05, 0.0),
    4: (0.00222199, 8.316463e-04, 0.0),
    5: (0.005078937, 8.913196e-04, 0.0),
    6: (-0.06610452, 8.067903e-04, 0.0),
    8: (-0.09215798, 2.833138e-04, 0.0),
    9: (-0.0001091084, 9.664308e-04, 0.0),
    10: (-71.19537, -1.096479e-04, 0.0),
    11: (-0.01898911, 9.0537e-06, 0.0),
    12: (-0.08950428, 4.303931e-04, -5.396444e-05),
    13: (1.814825, 9.087982e-04, 1.430575e-04),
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
