"""US11125976B2/embodiment-5: wide-angle lens, 4 elements, 1.19 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.19 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.52, 0.186, (1.545, 56.1)),  # 1
    (-1.754, 0.145, None),
    (0.0, 0.079, None),  # 3: stop
    (-4.398, 0.2, (1.66, 20.4)),
    (-3.099, 0.03, None),  # 5
    (-3.852, 0.822, (1.544, 56)),
    (-0.549, 0.03, None),
    (0.764, 0.28, (1.66, 20.4)),
    (0.455, 0.33, None),
    (0.0, 0.1, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-25.169, 3.5799e-01, -6.8343e-01, 5.5696e-01, -1.3731e-01, -1.1578e-02, 0.0, 0.0),
    2: (-72.539, 3.6014e-01, -1.2548e+00, 1.7284e+00, -7.7396e-01, 0.0, 0.0, 0.0),
    4: (52.898, 1.8884e-01, -1.538e+01, 1.2862e+02, -7.6095e+02, 0.0, 0.0, 0.0),
    5: (-95.951, 1.956e+00, -1.9289e+01, 7.3309e+01, -1.4084e+02, 0.0, 0.0, 0.0),
    6: (-99.0, 2.9465e+00, -2.3758e+01, 1.1072e+02, -2.9306e+02, 4.0786e+02, -2.2833e+02, 0.0),
    7: (-1.757, -4.1326e-01, -1.2501e+00, 1.1502e+01, -4.2757e+01, 6.7539e+01, -3.3172e+01, 0.0),
    8: (-4.6011, -7.5104e-01, 3.4605e+00, -1.5438e+01, 3.8323e+01, -5.4924e+01, 4.1801e+01, -1.2944e+01),
    9: (-3.3273, -2.4398e-01, -1.6036e-01, 4.5116e-01, -4.7238e-01, 2.1901e-01, -3.3361e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
