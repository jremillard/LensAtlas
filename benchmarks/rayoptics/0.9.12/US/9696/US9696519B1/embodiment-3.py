"""US9696519B1/embodiment-3: wide-angle lens, 5 elements, 1.53 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.53 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.154, 0.355, (1.535, 55.8)),  # 1
    (6.814, 0.967, None),
    (0.0, 0.025, None),  # 3: stop
    (3.138, 0.626, (1.544, 56)),
    (-1.043, 0.035, None),  # 5
    (-3.893, 0.25, (1.535, 55.8)),
    (2.144, 0.142, None),
    (2.656, 0.997, (1.535, 55.8)),
    (-0.795, 0.035, None),
    (1.977, 0.283, (1.66, 20.4)),  # 10
    (0.647, 0.45, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.643, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-28.974, 2.9643e-01, -2.1472e-01, 1.088e-01, -2.8884e-02, 2.8959e-03, 0.0, 0.0),
    2: (-90.0, 7.6545e-01, -6.1991e-01, 1.1538e+00, -1.4394e+00, 1.2542e+00, 0.0, 0.0),
    4: (20.0, -2.7076e-01, -3.099e-01, 6.604e-01, -6.835e+00, 0.0, 0.0, 0.0),
    5: (-1.1003, -4.2096e-01, -1.6826e-01, 1.3207e+01, -6.2038e+01, 1.1287e+02, -8.0175e+01, 0.0),
    6: (-3.231, -1.2722e+00, 5.4884e+00, -1.0259e+01, 8.8313e+00, -3.3043e+00, 4.0348e-01, 0.0),
    7: (-0.19457, -7.8879e-01, 1.5941e+00, -1.6685e+00, 1.0163e+00, -4.0366e-01, 7.6169e-02, 0.0),
    8: (-2.6496, -4.2643e-02, -6.2078e-02, 4.4639e-02, 1.5325e-02, -1.595e-02, 4.2082e-03, -4.557e-04),
    9: (-0.93538, 8.8807e-01, -2.2363e+00, 3.6782e+00, -3.5168e+00, 1.7078e+00, -3.191e-01, 8.089e-04),
    10: (-34.941, -1.0295e-01, -1.3177e+00, 2.3456e+00, -2.1004e+00, 9.328e-01, -1.5584e-01, 0.0),
    11: (-4.2829, -3.7312e-01, 2.576e-01, -1.0807e-01, 8.743e-03, 1.3967e-02, -6.1205e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
