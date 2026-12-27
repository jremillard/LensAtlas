"""US12386154B2/table-5: camera lens, 3 elements, 16 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.0938, 1.4, (1.537, 55.7)),  # 1: stop
    (27.535, 0.3, None),
    (3.5912, 0.6, (1.546, 56)),
    (6.1365, 0.15, None),
    (3.7308, 0.5, (1.668, 20.4)),  # 5
    (2.5271, 1.0, None),
    (0.0, 2.5, (1.519, 64.2)),
    (0.0, 3.0, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 3.0, (1.519, 64.2)),  # 10
    (0.0, 0.5, None),
    (0.0, 3.0, (1.519, 64.2)),
    (0.0, 2.5, (1.519, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.21, (1.519, 64.2)),  # 15
    (0.0, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.0483, -1.51e-05, 1.16e-05, 2.55e-06, 3.65e-07, 1.7e-08, -1.05e-08, -4.26e-09, -7.5e-10, 1.1e-10),
    2: (1.66, -1.14e-05, 6.45e-06, 1.44e-06, -7.67e-08, -1.31e-07, -4.88e-08, -1.19e-08, -1.68e-09, 2.42e-10),
    3: (-0.00785, 6.94e-06, -2.42e-05, -8.36e-06, -1.78e-06, -2.74e-07, -2.5e-08, 7.92e-10, 2.57e-10, -5.23e-10),
    4: (-0.00421, 2.71e-05, 2.36e-05, 6.55e-06, 1.13e-06, 8.54e-08, -2.27e-08, -1e-08, -6.3e-10, 1.38e-09),
    5: (0.003, -8.95e-06, -1.4e-05, -5.49e-06, -1.64e-06, -4.49e-07, -1.24e-07, -3.26e-08, -5.04e-09, 2.54e-09),
    6: (-0.00973, -1.62e-06, -1.08e-04, -5.37e-05, -1.87e-05, -5.02e-06, -8.43e-07, 6.31e-08, 5.86e-08, -2.77e-08),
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
