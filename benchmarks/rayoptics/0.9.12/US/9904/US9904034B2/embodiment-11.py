"""US9904034B2/embodiment-11: miniature camera lens, 4 elements, 2.54 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.54 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.126, None),  # 1: stop
    (1.065, 0.364, (1.544, 56)),
    (4.028, 0.301, None),
    (-1.565, 0.22, (1.66, 20.4)),
    (-2.17, 0.231, None),  # 5
    (-1.94, 0.386, (1.544, 56)),
    (-0.851, 0.29, None),
    (1.695, 0.3, (1.544, 56)),
    (0.679, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.73204, 7.9641e-02, -4.1794e-01, 2.1803e+00, -6.0951e+00, 0.0, 0.0, 0.0),
    3: (-90.0, 3.5831e-02, -1.2963e+00, 2.1422e+00, -6.0305e+00, 0.0, 0.0, 0.0),
    4: (4.687, -4.2757e-01, 6.3181e-01, -8.4214e+00, 4.2149e+01, -4.7083e+01, 0.0, 0.0),
    5: (-3.2001, -9.9887e-02, -1.0877e+00, 4.8641e+00, -1.5288e+01, 4.3836e+01, -3.9915e+01, 0.0),
    6: (0.033037, 7.5766e-01, -8.0202e-01, -1.191e+00, 3.5038e+00, -2.8883e+00, 8.1147e-01, 0.0),
    7: (-5.1133, -3.9575e-02, 1.6463e+00, -4.3953e+00, 5.4422e+00, -3.5618e+00, 1.1882e+00, -1.5984e-01),
    8: (-27.117, -6.1119e-02, -1.8367e-01, 2.2954e-01, -1.1303e-01, 2.8672e-02, -3.6913e-03, 1.8876e-04),
    9: (-4.9853, -1.7429e-01, 9.7125e-02, -5.4327e-02, 2.2721e-02, -5.7459e-03, 7.4487e-04, -3.6595e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
