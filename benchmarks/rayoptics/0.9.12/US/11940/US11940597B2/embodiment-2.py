"""US11940597B2/embodiment-2: telephoto lens, 4 elements, 12.56 mm, f/3.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 12.56 / 3.67

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.575, None),  # 1
    (2.832, 2.483, (1.543, 62.9)),
    (-25.655, 0.053, None),
    (14.023, 0.887, (1.839, 23.9)),
    (2.295, 0.289, None),  # 5
    (0.0, 0.23, None),  # 6: stop
    (5.314, 1.067, (1.704, 14)),
    (10.822, 0.239, None),
    (-17.195, 1.1, (1.634, 23.8)),
    (-18.835, 0.5, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.019735, 4.824e-05, 8.7141e-05, -6.5387e-05, 2.4119e-05, -2.9079e-06, 1.389e-08, 0.0),
    3: (0.0, 2.2265e-02, -3.082e-02, 3.1698e-02, -1.501e-02, 3.6399e-03, -1.0996e-03, 2.6999e-04),
    4: (0.0, -6.2159e-03, -1.8168e-02, 1.9755e-02, -2.8225e-03, -4.8065e-03, 1.9661e-03, -1.6419e-04),
    5: (-2.6153, -1.6485e-03, 4.5682e-03, -6.7564e-03, 4.135e-02, -4.7894e-02, 2.0056e-02, -2.6443e-03),
    7: (0.0, 1.3535e-02, 3.8687e-03, -4.6318e-03, 1.9445e-02, -1.1619e-02, -5.2645e-03, 4.1752e-03),
    8: (0.0, 1.9683e-02, 5.6418e-03, 1.3306e-02, -5.4764e-03, 2.5689e-02, -3.1855e-02, 1.0095e-02),
    9: (0.0, -2.2471e-02, 6.4581e-03, -7.0628e-03, 3.04e-02, -2.3075e-02, 5.5594e-03, -6.1269e-04),
    10: (0.0, -1.9684e-02, 5.0626e-04, -1.4144e-03, 2.3628e-03, -1.9859e-03, 6.9409e-04, -9.3026e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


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
