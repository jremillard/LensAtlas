"""US9256054B2/embodiment-1: miniature camera lens, 6 elements, 2.89 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.89 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.741, 0.334, (1.535, 56.3)),  # 1
    (2.758, 0.105, None),
    (0.0, -0.075, None),  # 3: stop
    (1.885, 0.295, (1.544, 55.9)),
    (4.656, 0.05, None),  # 5
    (1.796, 0.24, (1.639, 23.5)),
    (1.323, 0.174, None),
    (7.094, 0.323, (1.53, 55.8)),
    (-4.372, 0.324, None),
    (-2.576, 0.259, (1.65, 21.4)),  # 10
    (-7.597, 0.045, None),
    (1.204, 0.636, (1.535, 55.7)),
    (1.088, 0.4, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.365, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0793, -1.0994e-01, 3.8737e-02, -3.28e-01, 8.6255e-01, -7.5958e-01, 1.9722e-01, 0.0),
    2: (3.7626, -1.825e-01, -4.0614e-01, 1.2286e+00, 1.4736e-01, -3.3833e+00, 2.9607e+00, 0.0),
    4: (3.2993, 9.0064e-02, -3.5317e-01, -2.086e-02, 2.0486e+00, -2.9764e+00, -1.741e+00, 0.0),
    5: (4.3355, -6.6253e-02, 1.7093e-01, -2.7167e+00, 3.9906e+00, 1.0922e+00, -5.5533e+00, 0.0),
    6: (-3.2797, -4.4825e-01, 8.6399e-02, -7.497e-01, -1.6803e+00, 1.166e+01, -1.0714e+01, 0.0),
    7: (-5.0731, -1.01e-01, 2.5392e-01, -2.7246e+00, 1.0132e+01, -1.6404e+01, 1.103e+01, 0.0),
    8: (20.0, 5.262e-02, -1.7273e-01, 1.3448e+00, -3.2058e+00, 4.8598e-02, 8.4651e+00, -8.7671e+00),
    9: (-23.82, 3.4607e-02, -6.6624e-01, 2.695e+00, -5.0376e+00, 5.1401e+00, -2.1425e+00, 0.0),
    10: (-32.13, 4.9441e-01, -2.5936e+00, 8.4587e+00, -2.2535e+01, 3.7891e+01, -3.4686e+01, 1.2786e+01),
    11: (-20.902, -3.9135e-01, 1.8778e+00, -5.5956e+00, 9.0074e+00, -8.106e+00, 3.7738e+00, -7.0305e-01),
    12: (-19.879, -5.4184e-01, 3.0393e-01, -6.4734e-02, 2.7649e-03, 5.5503e-03, 4.1216e-04, -1.1145e-03),
    13: (-5.5046, -2.492e-01, 1.5074e-01, -6.0984e-02, 8.7002e-03, 4.8607e-04, -1.2407e-04, 0.0),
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
