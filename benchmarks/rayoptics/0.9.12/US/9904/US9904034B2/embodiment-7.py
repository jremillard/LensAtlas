"""US9904034B2/embodiment-7: miniature camera lens, 4 elements, 2.57 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.57 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.147, 0.293, (1.544, 56)),  # 1
    (4.726, 0.116, None),
    (0.0, 0.28, None),  # 3: stop
    (-1.503, 0.23, (1.66, 20.4)),
    (-2.968, 0.42, None),  # 5
    (-4.746, 0.526, (1.544, 56)),
    (-0.884, 0.1, None),
    (6.938, 0.7, (1.544, 56)),
    (1.038, 0.486, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.208, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.081932, 9.1854e-02, 2.2474e-01, -3.8994e-01, 1.9157e+00, -1.5101e+00, 0.0, 0.0),
    2: (-34.653, 1.435e-01, -1.4289e-01, 1.1984e+00, -3.4524e+00, 2.8676e+00, 0.0, 0.0),
    4: (-2.969, -1.0772e-01, -7.8748e-01, 2.0093e+00, -9.0572e+00, 8.3066e+00, 1.8202e+00, 0.0),
    5: (-33.321, -6.4649e-03, -2.1462e-01, 6.336e-02, -4.9418e-01, -4.1936e-01, 0.0, 0.0),
    6: (-10.735, 1.1343e-01, -2.5192e-01, 1.7595e-01, -8.3226e-02, 7.2736e-02, -1.0127e-01, -2.7564e-02),
    7: (-1.9278, 8.1966e-02, -3.3251e-01, 4.5144e-01, -3.2474e-01, 1.7358e-01, -3.8369e-03, 6.0588e-04),
    8: (-72.351, -8.3585e-02, -1.2619e-01, 2.6188e-01, -1.6959e-01, 5.485e-02, -9.0373e-03, -1.7742e-04),
    9: (-5.3958, -1.1417e-01, 6.9541e-02, -4.7923e-02, 2.3733e-02, -8.4327e-03, 1.8826e-03, 0.0),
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
