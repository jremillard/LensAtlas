"""US12386154B2/table-1: camera lens, 4 elements, 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 18 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.3057, 1.4, (1.537, 55.7)),  # 1: stop
    (167.727, 0.3, None),
    (429.758, 0.6, (1.668, 20.4)),
    (54.126, 0.2, None),
    (4.7978, 0.6, (1.546, 56)),  # 5
    (6.3194, 0.15, None),
    (5.5711, 0.5, (1.62, 25.9)),
    (3.3441, 1.0, None),
    (0.0, 2.5, (1.519, 64.2)),
    (0.0, 3.0, (1.519, 64.2)),  # 10
    (0.0, 0.5, None),
    (0.0, 4.0, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 3.0, (1.519, 64.2)),
    (0.0, 2.5, (1.519, 64.2)),  # 15
    (0.0, 0.5, None),
    (0.0, 0.21, (1.519, 64.2)),
    (0.0, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.057, -3.35e-05, -1.02e-06, 7.38e-08, 2.42e-08, 4.44e-09, 6.15e-10, 3.68e-11, -1.52e-11, -8.19e-12),
    2: (-1140.0, 1.83e-05, 4.04e-07, -3.13e-08, -1.39e-08, -4.24e-09, -9.97e-10, -1.62e-10, -6.19e-12, 8.24e-12),
    3: (-2230.0, -8.5e-06, 2.89e-07, 7.42e-08, 1.71e-08, 5.29e-09, 1.47e-09, 3.27e-10, 5.38e-11, 3.62e-12),
    4: (22.5, 1.03e-05, 9.24e-07, 2.94e-07, 7.15e-08, 1.23e-08, 1.23e-09, -1.36e-10, -1.25e-10, -4.77e-11),
    5: (-0.0161, -2.37e-05, -3.01e-06, -8e-07, -2.06e-07, -4.49e-08, -8.08e-09, -1.04e-09, 8.63e-12, 7.06e-11),
    6: (-0.0167, 2.65e-05, 3.23e-06, 8.21e-07, 2.31e-07, 5.56e-08, 1.09e-08, 1.38e-09, -1.17e-10, -1.72e-10),
    7: (-0.0336, -3.47e-05, -4.82e-06, -1.25e-06, -4.08e-07, -1.27e-07, -3.65e-08, -9.98e-09, -2.64e-09, -6.95e-10),
    8: (-0.00263, 1.34e-05, -1.81e-05, -8.03e-06, -2.53e-06, -7.13e-07, -1.9e-07, -4.13e-08, -9.22e-09, -1.11e-09),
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
# From surface 8, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[7:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
