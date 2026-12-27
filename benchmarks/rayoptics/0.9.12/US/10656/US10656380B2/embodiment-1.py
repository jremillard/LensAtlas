"""US10656380B2/embodiment-1: wide-angle lens, 7 elements, 1.91 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.91 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.691, 0.218, (2.144, 17.8)),  # 1
    (-2.305, 0.016, None),
    (0.0, 0.044, None),  # 3: stop
    (308.78, 0.267, (1.544, 55.9)),
    (28.365, 0.061, None),  # 5
    (2.876, 0.346, (1.544, 55.9)),
    (-3.186, 0.111, None),
    (-4.248, 0.2, (1.669, 19.5)),
    (5.79, 0.126, None),
    (-1.742, 0.844, (1.544, 55.9)),  # 10
    (-0.656, 0.035, None),
    (2.798, 0.25, (1.669, 19.5)),
    (1.383, 0.037, None),
    (0.671, 0.25, (1.544, 55.9)),
    (0.515, 0.7, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.286, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.4448, -2.3636e-02, -1.8841e-02, 2.2536e-01, -1.4957e-01, 0.0, 0.0, 0.0),
    2: (-8.0405, -4.7006e-02, 8.7654e-02, -2.9638e-02, 9.8025e-02, 0.0, 0.0, 0.0),
    4: (-90.0, -2.5668e-01, 2.7268e-01, -2.2951e+00, -3.7977e+00, 0.0, 0.0, 0.0),
    5: (20.0, -1.0193e+00, -8.7515e-01, 2.0434e+00, -4.4659e+00, 0.0, 0.0, 0.0),
    6: (-21.418, -4.4016e-01, -1.2339e+00, 7.494e-01, -3.932e+00, 7.8012e+00, 0.0, 0.0),
    7: (-42.009, -1.4138e-01, 3.1113e-01, -1.8077e+00, 1.9438e+00, -1.2493e+00, 0.0, 0.0),
    8: (10.558, -9.5529e-01, 1.4373e+00, -1.4897e+00, 1.274e+00, -1.055e+00, 4.662e-01, 0.0),
    9: (-35.117, -7.3912e-01, 1.5783e+00, -2.2541e+00, 2.1406e+00, -1.2093e+00, 3.1084e-01, -2.0218e-02),
    10: (-14.745, -3.6296e-01, 1.0847e+00, -1.2539e+00, 7.5463e-01, -2.2478e-01, 2.4886e-02, 0.0),
    11: (-1.9189, -1.1895e-01, -9.0242e-02, 3.1575e-01, -6.0334e-01, 6.5194e-01, -2.9335e-01, 4.4743e-02),
    12: (-68.796, 3.9817e-01, -5.3918e-01, 3.4973e-01, -1.2636e-01, 2.3733e-02, -1.9241e-03, 2.9235e-05),
    13: (-3.5719, 1.8517e-01, -3.2718e-01, 2.2479e-01, -8.5932e-02, 1.8484e-02, -2.0801e-03, 9.5006e-05),
    14: (-1.9269, -3.1011e-01, 2.8735e-01, -1.7575e-01, 5.8107e-02, -1.0207e-02, 9.0122e-04, -3.1449e-05),
    15: (-2.9538, -1.7219e-01, 1.3242e-01, -6.6951e-02, 1.8025e-02, -2.5533e-03, 1.7769e-04, -4.7505e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
