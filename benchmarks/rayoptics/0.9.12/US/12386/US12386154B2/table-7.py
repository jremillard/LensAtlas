"""US12386154B2/table-7: camera lens, 3 elements, 16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.2689, 1.4, (1.537, 55.7)),  # 1: stop
    (35.4841, 0.3, None),
    (3.5988, 0.6, (1.546, 56)),
    (5.875, 0.15, None),
    (3.7972, 0.5, (1.668, 20.4)),  # 5
    (2.5753, 1.0, None),
    (0.0, 2.5, (1.519, 64.2)),
    (0.0, 5.0, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 5.0, (1.519, 64.2)),  # 10
    (0.0, 2.5, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.21, (1.519, 64.2)),
    (0.0, 0.097, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.00364, -2.95e-06, 5.35e-06, 1.6e-06, 3.26e-07, 4.7e-08, 2.66e-09, -1.09e-09, -4.79e-10, -9.72e-11),
    2: (0.174, -3.24e-07, 5.96e-06, 1.5e-06, 1.69e-07, -1.79e-08, -1.64e-08, -5.8e-09, -1.5e-09, -2.87e-10),
    3: (-0.00516, -1.28e-06, -1.45e-05, -5.1e-06, -1.19e-06, -2.21e-07, -3.17e-08, -2.57e-09, 3.03e-10, 1.6e-10),
    4: (0.0513, 2.3e-05, 1.47e-05, 4.68e-06, 1.07e-06, 1.89e-07, 2.41e-08, 9.61e-10, -5.06e-10, -1.29e-10),
    5: (-0.000675, 5.64e-07, -2.29e-06, -1.82e-06, -6.97e-07, -2.35e-07, -8.17e-08, -2.87e-08, -9.24e-09, -2.24e-09),
    6: (-0.00707, -1.07e-05, -7.07e-05, -3.4e-05, -1.25e-05, -3.84e-06, -9.47e-07, -1.53e-07, -5.21e-09, -9.11e-09),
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
# From surface 6, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[5:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
