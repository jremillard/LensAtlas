"""US9341815B1/embodiment-8: miniature camera lens, 3 elements, 1.97 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.97 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.851, 0.486, (1.507, 56.8)),  # 1
    (-97.921, 0.029, None),
    (0.0, 0.385, None),  # 3: stop
    (-0.767, 0.375, (1.57, 30.2)),
    (-0.484, 0.149, None),  # 5
    (5.604, 0.2, (1.615, 23.4)),
    (0.553, 0.27, None),
    (0.0, 0.3, (1.57, 30.2)),
    (0.0, 0.109, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.070344, -1.7581e-01, 6.0806e-01, -5.1866e+00, 9.7123e+00, 4.3444e+00, -8.1166e+01, 1.0266e+02),
    2: (-90.0, -2.2401e-01, -4.3152e-01, -3.0812e+00, 1.0331e+01, 0.0, 0.0, 0.0),
    4: (-6.6076, -1.9018e+00, -1.8886e+01, 3.1337e+02, -2.5527e+03, 1.3826e+04, -4.2587e+04, 5.3537e+04),
    5: (-3.4153, -2.5529e+00, 1.1223e+01, -5.4473e+01, 2.2084e+02, -3.1587e+02, 1.8698e+01, 1.2883e+02),
    6: (-17.713, -5.4677e+00, 3.2609e+01, -1.3676e+02, 3.9497e+02, -7.2324e+02, 7.3446e+02, -3.0926e+02),
    7: (-12.526, -1.6984e+00, 4.655e+00, -7.527e+00, 3.1265e+00, 7.887e+00, -1.191e+01, 4.9157e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
