"""US10437017B2/embodiment-3: miniature camera lens, 5 elements, 5.5 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.5 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.474, None),  # 1: stop
    (1.405, 0.688, (1.545, 56.1)),
    (11.31, 0.234, None),
    (-7.201, 0.233, (1.639, 23.5)),
    (4.22, 0.302, None),  # 5
    (0.0, 0.113, None),
    (9.541, 0.26, (1.661, 20.3)),
    (25.586, 1.03, None),
    (2.875, 0.334, (1.544, 56)),
    (1.685, 0.33, None),  # 10
    (7.791, 0.519, (1.661, 20.3)),
    (11.546, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.651, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20304, 1.0478e-02, 6.6188e-03, 1.2483e-02, -1.2065e-02, 1.2508e-02, 0.0, 0.0),
    3: (54.386, -2.4039e-02, 1.1625e-01, -1.897e-01, 2.0179e-01, -9.1631e-02, 0.0, 0.0),
    4: (-57.101, -1.2549e-02, 2.9212e-01, -4.8578e-01, 4.0439e-01, -1.7555e-01, 0.0, 0.0),
    5: (-24.084, 4.9621e-02, 4.542e-01, -1.0744e+00, 2.0228e+00, -2.1965e+00, 1.006e+00, 0.0),
    7: (-55.758, -1.9073e-01, 2.8478e-01, -3.3706e-01, 5.471e-01, -4.7872e-01, 1.4821e-01, 0.0),
    8: (14.67, -1.6439e-01, 2.4119e-01, -2.7153e-01, 3.8988e-01, -2.7712e-01, 6.7885e-02, 0.0),
    9: (-0.70661, -2.7477e-01, 1.1925e-01, -9.5767e-02, 6.7685e-02, -2.5468e-02, 4.8593e-03, -3.7726e-04),
    10: (-7.3296, -1.1643e-01, 2.0462e-02, 2.0076e-03, -4.7529e-03, 2.3925e-03, -5.5295e-04, 4.76e-05),
    11: (4.6614, -7.1343e-02, 3.6478e-02, -1.2992e-02, 2.4539e-03, -1.8914e-04, -4.3569e-06, 1.068e-06),
    12: (15.151, -6.6769e-02, 1.6753e-02, 2.2925e-03, -2.7912e-03, 7.1999e-04, -8.0934e-05, 3.4695e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
