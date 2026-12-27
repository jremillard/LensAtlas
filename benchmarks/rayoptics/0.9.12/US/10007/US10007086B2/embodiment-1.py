"""US10007086B2/embodiment-1: camera lens, 8 elements, 3.67 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.67 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.669, 0.8, (1.729, 54.7)),  # 1
    (2.413, 1.602, None),
    (-65.926, 0.6, (1.603, 38)),
    (7.278, 0.1, None),
    (10.091, 2.793, (2.144, 17.8)),  # 5
    (30.373, 0.1, None),
    (0.0, 0.1, None),  # 7: stop
    (6.68, 2.795, (1.786, 44.2)),
    (-3.92, 0.103, None),
    (-8.765, 0.6, (1.844, 24.8)),  # 10
    (5.247, 0.162, None),
    (7.165, 2.941, (1.729, 54.7)),
    (-8.809, 0.1, None),
    (7.308, 1.273, (1.729, 54.7)),
    (11.029, 0.1, None),  # 15
    (5.445, 0.8, (1.729, 54.7)),
    (5.39, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 2.034, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.81166, 1.5899e-04, -6.9243e-05, 3.4945e-05, -5.2221e-06, 0.0),
    6: (55.467, 1.0212e-03, 5.3267e-04, -1.4216e-04, 2.2537e-05, 3.2813e-06),
    10: (1.4925, -1.1629e-03, -2.8426e-04, -1.133e-05, 5.5461e-06, -1.2435e-06),
    11: (0.84227, -3.5904e-04, -2.1883e-04, -3.2271e-07, 1.4112e-06, -1.5844e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
