"""US9103962B2/embodiment-7: wide-angle lens, 6 elements, 2.93 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.93 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (115.387, 0.889, (1.53, 55.8)),  # 1
    (2.767, 2.519, None),
    (-1.955, 0.5, (1.583, 30.2)),
    (-1.824, 0.52, None),
    (101.847, 1.516, (1.53, 55.8)),  # 5
    (-3.234, -0.142, None),
    (0.0, 0.946, None),  # 7: stop
    (13.326, 1.418, (1.589, 61.3)),
    (-3.037, 0.453, None),
    (-1.553, 0.583, (1.632, 23.4)),  # 10
    (-35.396, 0.114, None),
    (2.865, 1.0, (1.53, 55.8)),
    (-15.328, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.1, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.707, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.0, 2.3683e-02, -4.4242e-03, 6.0152e-04, -6.1003e-05, 4.18e-06, -1.627e-07, 2.6776e-09),
    2: (-0.90974, 3.6901e-02, 4.7567e-03, -5.2174e-03, 2.0848e-03, -5.175e-04, 6.7258e-05, -3.4367e-06),
    3: (-3.6626, 3.7032e-05, 1.6311e-02, -1.5064e-02, 5.9231e-03, -1.1603e-03, 1.1169e-04, -4.2269e-06),
    4: (-5.6849, -4.6717e-03, 3.2698e-02, -2.3956e-02, 9.4515e-03, -2.1002e-03, 2.7754e-04, -1.786e-05),
    5: (20.0, 6.9767e-02, -4.8642e-02, 2.6098e-02, -1.0857e-02, 3.0796e-03, -5.0589e-04, 3.6995e-05),
    6: (-49.43, -1.266e-01, 1.4085e-01, -1.1649e-01, 6.1592e-02, -1.9353e-02, 3.2269e-03, -2.1029e-04),
    10: (-5.5581, -5.0647e-03, -3.6474e-02, 4.9002e-02, -3.9721e-02, 1.8123e-02, -4.296e-03, 4.1339e-04),
    11: (5.3152, 6.2647e-02, -4.3566e-02, 2.8443e-02, -1.404e-02, 4.4322e-03, -7.6265e-04, 5.4025e-05),
    12: (-15.061, -1.3352e-02, 6.79e-03, -3.0264e-03, 6.6473e-04, -3.0602e-06, -1.4898e-05, 1.2408e-06),
    13: (2.5652, -2.3366e-02, 1.2726e-02, -6.7181e-03, 2.3621e-03, -5.2293e-04, 6.8187e-05, -3.8475e-06),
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
