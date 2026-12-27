"""US10698178B2/embodiment-1: telephoto lens, 5 elements, 14.46 mm, f/3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 14.46 / 3.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.35, (1.582, 30.2)),  # 1
    (0.0, 0.013, None),
    (0.0, 0.007, None),
    (2.792, 2.0, (1.534, 55.9)),
    (54.98, 0.124, None),  # 5
    (11.785, 0.2, (1.66, 20.4)),
    (6.083, 0.377, None),
    (-14.758, 0.2, (1.614, 26)),
    (12.189, 0.093, None),
    (0.0, 0.95, None),  # 10: stop
    (-12.748, 1.5, (1.68, 18.4)),
    (-8.716, 0.252, None),
    (-83.56, 0.3, (1.544, 56)),
    (8.825, 0.64, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 5.586, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.5522e-03, -1.0631e-03, 2.4428e-04, -3.262e-05, 5.3387e-07, 0.0, 0.0),
    2: (0.0, 4.639e-03, -2.3462e-03, 7.0486e-04, -1.2252e-04, 6.4823e-06, 0.0, 0.0),
    4: (0.352, 8.5328e-04, -1.1497e-03, 4.6409e-04, -8.0966e-05, 5.2453e-06, 0.0, 0.0),
    5: (-90.0, -1.5862e-02, 2.3329e-02, -1.0413e-02, 2.2164e-03, -1.2816e-04, 0.0, 0.0),
    6: (31.121, -2.778e-02, 1.6394e-02, -7.6832e-04, -5.5651e-03, 2.4847e-03, -3.2964e-04, 0.0),
    7: (5.655, -9.1168e-03, -8.3142e-03, 9.7412e-03, -3.8494e-03, 5.7799e-04, 0.0, 0.0),
    8: (-90.0, 2.8954e-02, -6.9822e-02, 5.6803e-02, -2.21e-02, 3.4327e-03, -3.3937e-05, 0.0),
    9: (0.0, 2.4312e-02, -6.7696e-02, 5.6468e-02, -2.8991e-02, 7.4811e-03, -7.1257e-04, 0.0),
    11: (59.788, -1.0266e-02, -7.447e-03, 6.8951e-03, -1.1494e-02, 6.7307e-03, -1.9844e-03, 3.1702e-04),
    12: (-1.0, -5.2067e-02, 5.3634e-02, -3.1555e-02, 8.7652e-03, -2.3943e-03, 1.0738e-03, -1.9956e-04),
    13: (90.0, -2.0092e-01, 1.6506e-01, -6.2518e-02, -1.5036e-02, 2.1579e-02, -6.8571e-03, 7.4698e-04),
    14: (-75.884, -1.2836e-01, 1.1255e-01, -6.3725e-02, 1.734e-02, -2.4803e-05, -1.0384e-03, 1.6164e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 11, 5: 13}  # number: front surface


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
