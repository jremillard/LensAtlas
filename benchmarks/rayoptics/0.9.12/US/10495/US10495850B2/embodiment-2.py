"""US10495850B2/embodiment-2: miniature camera lens, 6 elements, 4.46 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.46 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.302, 0.6, (1.804, 46.5)),  # 1
    (3.003, 0.899, None),
    (4.508, 2.394, (1.804, 46.5)),
    (-14.529, 0.138, None),
    (0.0, 0.106, None),  # 5: stop
    (7.067, 0.43, (1.66, 20.4)),
    (3.044, 0.387, None),
    (5.15, 1.965, (1.544, 56)),
    (-2.548, 0.04, None),
    (3.309, 0.456, (1.584, 28.2)),  # 10
    (2.483, 1.082, None),
    (2.51, 0.462, (1.584, 28.2)),
    (1.374, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.425, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (41.53, -7.0869e-02, 6.2889e-02, -2.572e-01, 5.3637e-01, -5.5513e-01, 2.1301e-01, 0.0),
    7: (-2.8042, -4.5496e-02, 2.8957e-02, -5.4734e-02, 8.4714e-02, -6.4204e-02, 1.7563e-02, 0.0),
    8: (-39.572, 3.5405e-02, -1.8067e-02, 7.3103e-03, -4.8275e-04, -4.0109e-04, 9.7436e-05, -6.2922e-06),
    9: (-1.0739, -1.5137e-02, 3.0012e-02, -3.4676e-02, 2.1955e-02, -8.0162e-03, 1.5886e-03, -1.2654e-04),
    10: (-19.862, 2.589e-02, -1.311e-02, -2.1475e-03, 1.986e-03, -7.9384e-04, 1.5108e-04, -9.7326e-06),
    11: (-1.6725, -2.6194e-02, 2.0749e-02, -1.2982e-02, 3.9016e-03, -6.1488e-04, 4.957e-05, -1.6171e-06),
    12: (-23.069, -7.7868e-02, 1.0657e-02, 1.0907e-03, -3.2962e-04, 2.0204e-05, 1.9218e-07, -3.8682e-08),
    13: (-6.5311, -4.2501e-02, 8.0442e-03, -9.374e-04, 3.7997e-05, 2.3619e-06, -2.1076e-07, 2.4072e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
