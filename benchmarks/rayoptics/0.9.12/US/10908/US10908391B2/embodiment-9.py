"""US10908391B2/embodiment-9: miniature camera lens, 4 elements, 2.35 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 350.0
STOP = 3
EPD = 2.35 / 1.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.688, 0.549, (1.617, 23.5)),  # 1
    (3.244, 0.126, None),
    (0.0, 0.3, None),  # 3: stop
    (5.657, 0.403, (1.617, 23.5)),
    (11.049, 0.251, None),  # 5
    (-1.861, 0.521, (1.617, 23.5)),
    (-1.13, 0.03, None),
    (1.152, 0.398, (1.634, 20.4)),
    (0.948, 0.6, None),
    (0.0, 0.21, (1.508, 64.2)),  # 10
    (0.0, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-13.734, 2.9002e-01, -3.6358e-01, 3.9483e-01, -3.058e-01, 1.4923e-01, -3.8456e-02, 0.0),
    2: (-89.657, 2.4773e-01, -6.2436e-01, 1.0104e+00, -1.0381e+00, 5.3402e-01, -1.079e-01, 0.0),
    4: (8.3485, -8.3998e-02, -1.231e-01, -2.4484e-01, 5.7322e-01, -6.6121e-01, 2.7122e-01, 0.0),
    5: (75.718, 7.1788e-02, -2.9357e-01, 2.6791e-01, -1.2575e-01, -2.5169e-01, 2.8788e-01, -8.117e-02),
    6: (-1.5061, 3.9047e-01, -7.5768e-01, 8.4409e-01, -1.4242e-01, -7.6366e-01, 7.1453e-01, -1.9294e-01),
    7: (-2.2318, 7.1618e-02, -5.5409e-01, 1.2616e+00, -1.6599e+00, 1.2907e+00, -5.2636e-01, 8.7082e-02),
    8: (-0.87602, -3.1363e-01, 1.0677e-01, -1.6117e-02, -3.5388e-03, 9.743e-05, 8.0087e-04, -1.4584e-04),
    9: (-1.1328, -3.7316e-01, 2.5056e-01, -1.406e-01, 5.6171e-02, -1.4672e-02, 2.1287e-03, -1.2382e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
