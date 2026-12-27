"""US9274310B1/embodiment-6: miniature camera lens, 3 elements, 1.976 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.976 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.13, 0.3, (1.544, 55.9)),  # 1: stop
    (3.22, 0.4, None),
    (-1.56, 0.83, (1.544, 55.9)),
    (-0.56, 0.03, None),
    (1.01, 0.26, (1.642, 22)),  # 5
    (0.46, 0.35, None),
    (0.0, 0.61, (1.517, 64.2)),
    (0.0, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.905, 9.957e-01, -2.2983e+00, 6.0966e+00, -6.5364e+00, 1.8006e+00, 2.8817e-02, 0.0),
    2: (15.108, 7.7477e-02, -4.3942e-02, 2.2304e+00, -6.8565e+00, 1.5178e+01, -6.346e+00, 0.0),
    3: (-0.82784, -1.7217e-01, -1.6004e+00, 2.0503e+00, -9.6883e-01, 4.2265e+00, -1.3111e+00, 0.0),
    4: (-0.79302, 8.3617e-01, -1.5997e+00, 1.3744e+00, 4.8172e-01, -2.3158e+00, 1.9534e+00, 0.0),
    5: (-21.839, -1.6896e-01, -2.0626e-01, 4.0391e-01, -2.011e-01, 2.0472e-02, -2.1246e-04, 0.0),
    6: (-4.7611, -2.5752e-01, 2.0412e-01, -1.3181e-01, 6.9668e-02, -2.2831e-02, 2.659e-03, 3.3931e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
