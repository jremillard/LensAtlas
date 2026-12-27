"""US10606035B2/embodiment-5: miniature camera lens, 7 elements, 3.94 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.94 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.411, None),  # 1: stop
    (1.737, 0.598, (1.545, 56)),
    (7.178, 0.05, None),
    (4.907, 0.23, (1.66, 20.4)),
    (2.697, 0.242, None),  # 5
    (3.474, 0.293, (1.544, 56)),
    (4.906, 0.246, None),
    (9.195, 0.448, (1.66, 20.4)),
    (7.582, 0.159, None),
    (-2.959, 0.546, (1.547, 52.9)),  # 10
    (-1.466, 0.05, None),
    (3.629, 0.35, (1.642, 21.3)),
    (2.475, 0.35, None),
    (1.81, 0.36, (1.544, 56)),
    (1.123, 0.5, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.388, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10042, -5.4966e-03, 2.2588e-02, -4.8802e-02, 5.019e-02, -2.3903e-02, 0.0, 0.0),
    3: (-26.892, -2.7792e-02, 5.8394e-02, -1.138e-01, 7.7993e-02, -2.1053e-02, 0.0, 0.0),
    4: (-90.0, 1.006e-02, -3.0093e-02, -1.1833e-03, 6.8447e-03, 2.4728e-02, -9.9454e-03, 0.0),
    5: (-16.466, 4.4515e-02, -6.9434e-02, 5.5014e-02, -2.7778e-02, 3.1595e-02, 0.0, 0.0),
    6: (-23.238, 2.1767e-03, 9.2372e-03, -1.6688e-01, 1.066e-01, 0.0, 0.0, 0.0),
    7: (-90.0, 4.5801e-03, -1.3826e-02, -9.5541e-02, 5.9207e-02, 0.0, 0.0, 0.0),
    8: (34.909, -1.5161e-01, 3.3927e-02, -4.3321e-02, 4.6448e-03, 4.2287e-03, 3.9429e-03, 0.0),
    9: (-75.249, -1.0668e-01, 5.3195e-02, -5.9052e-02, 2.9796e-02, -4.6891e-03, -3.0021e-03, 1.9547e-03),
    10: (-0.3716, -3.95e-02, 1.1021e-01, -7.6836e-02, 2.3148e-02, 9.9355e-04, -1.2062e-03, 0.0),
    11: (-1.1327, -4.69e-02, 1.3889e-01, -1.4182e-01, 9.2356e-02, -2.7016e-02, 2.1408e-03, 1.984e-04),
    12: (1.7314, -1.0069e-01, 6.4311e-02, -7.505e-02, 4.2233e-02, -1.5854e-02, 3.4273e-03, -2.8306e-04),
    13: (-4.2107, -8.9882e-02, 4.9731e-02, -3.1373e-02, 1.0617e-02, -1.8922e-03, 1.8001e-04, -8.006e-06),
    14: (-14.495, -2.2346e-01, 7.87e-02, -1.2597e-02, 1.4587e-03, -2.2403e-04, 2.8918e-05, -1.5088e-06),
    15: (-5.5865, -1.634e-01, 8.4378e-02, -3.5495e-02, 1.0245e-02, -1.807e-03, 1.7223e-04, -6.6932e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
