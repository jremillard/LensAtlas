"""US12386154B2/table-11: camera lens, 4 elements, 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 18 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.5295, 1.4, (1.537, 55.7)),  # 1: stop
    (71.2541, 0.3, None),
    (33.5535, 0.6, (1.668, 20.4)),
    (36.8741, 0.2, None),
    (15.2751, 0.6, (1.546, 56)),  # 5
    (38.068, 0.15, None),
    (5.7571, 0.5, (1.668, 20.4)),
    (3.7105, 1.0, None),
    (0.0, 2.0, (1.519, 64.2)),
    (0.0, 3.111, (1.519, 64.2)),  # 10
    (0.0, 2.9, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 2.9, (1.519, 64.2)),
    (0.0, 3.8, (1.519, 64.2)),
    (0.0, 2.44, (1.519, 64.2)),  # 15
    (0.0, 0.3, None),
    (0.0, 0.21, (1.519, 64.2)),
    (0.0, 0.096, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.248, -1.73e-04, -5.53e-06, 2.41e-08, 1.2e-08, -2.96e-09, -1.13e-09, -1.85e-10, -8.75e-12, 5.82e-12),
    2: (-99.0, 7.97e-05, -3.86e-07, -4.04e-07, -6.08e-08, -6.02e-09, -2.54e-10, 7.9e-11, 3.67e-11, 1.2e-11),
    3: (-99.0, -6.5e-05, -1.79e-06, 8.54e-08, 5.37e-08, 1.32e-08, 2.52e-09, 3.7e-10, 2.27e-11, -1.12e-11),
    4: (-99.0, 4.54e-05, 3.17e-06, 5.13e-07, 6.01e-08, 3.68e-09, -5.61e-10, -2.71e-10, -6.11e-11, -7.36e-12),
    5: (1.05, 2.93e-05, 5.38e-06, 1.55e-07, 9.56e-09, 6.85e-09, 2.24e-09, 5.21e-10, 1.08e-10, 2.39e-11),
    6: (-99.0, -7.44e-05, -7.12e-06, 1.93e-07, 8.31e-08, 8.13e-09, -1.56e-10, -3.15e-10, -1.51e-10, -7.23e-11),
    7: (0.179, -7.87e-07, -7.08e-06, -3.07e-06, -6.91e-07, -1.42e-07, -3.09e-08, -7.32e-09, -1.8e-09, -4.33e-10),
    8: (-0.0364, -6.69e-05, -1.8e-05, -3.26e-06, -1.19e-06, -3.9e-07, -1.03e-07, -1.67e-08, -3.82e-09, -1.09e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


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
# From surface 8, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[7:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
