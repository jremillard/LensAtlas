"""US10782505B2/embodiment-2: miniature camera lens, 6 elements, 6.55 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.55 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.789, 0.672, (1.545, 56)),  # 1
    (10.48, 0.205, None),
    (0.0, -0.091, None),  # 3: stop
    (7.707, 0.296, (1.545, 56)),
    (31.073, 0.037, None),  # 5
    (5.915, 0.218, (1.669, 19.5)),
    (2.588, 1.394, None),
    (-24.84, 0.237, (1.544, 56)),
    (8.803, 0.751, None),
    (-5.259, 0.633, (1.639, 23.2)),  # 10
    (-2.154, 0.04, None),
    (-2.276, 0.284, (1.544, 56)),
    (41.336, 0.284, None),
    (0.0, 0.104, (1.517, 64.2)),
    (0.0, 0.757, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.3759, 6.3586e-03, -5.237e-03, 7.3474e-03, -4.3648e-03, 7.9774e-04, 0.0, 0.0),
    2: (-5.7703, -4.5684e-04, -4.6376e-04, -1.1908e-04, 1.284e-04, 1.3641e-04, 0.0, 0.0),
    4: (3.7692, 1.2632e-04, 1.1715e-04, -1.4386e-04, -3.2197e-04, -2.9461e-04, 0.0, 0.0),
    5: (90.0, -1.8577e-01, 5.1008e-01, -6.5874e-01, 4.6001e-01, -1.7305e-01, 2.7423e-02, 0.0),
    6: (-61.72, -1.894e-01, 6.0594e-01, -8.1854e-01, 6.2351e-01, -2.5961e-01, 4.6611e-02, 0.0),
    7: (-35.453, 1.7341e-01, -1.5408e-01, 2.231e-01, -1.7087e-01, 6.0324e-02, 0.0, 0.0),
    8: (2.6611, -2.9814e-03, -6.528e-02, 2.5433e-01, -3.0953e-01, 1.6581e-01, -3.6991e-02, 0.0),
    9: (30.245, 1.4709e-02, -5.6375e-02, 2.1187e-01, -1.9289e-01, 7.5884e-02, -1.2237e-02, 0.0),
    10: (13.078, -3.5722e-02, -4.0305e-02, -8.7259e-02, 1.4148e-01, -8.2515e-02, 1.8596e-02, 0.0),
    11: (0.58196, 1.4196e-02, -7.3757e-02, 3.8755e-02, -1.7804e-04, -9.287e-03, 2.8627e-03, 0.0),
    12: (-8.0952, -2.0545e-01, 2.0829e-01, -8.722e-02, -1.0173e-02, 1.9617e-02, -5.4955e-03, 4.9248e-04),
    13: (-26.636, -1.775e-01, 2.1105e-01, -1.4769e-01, 5.7728e-02, -1.3096e-02, 1.577e-03, -7.6817e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
