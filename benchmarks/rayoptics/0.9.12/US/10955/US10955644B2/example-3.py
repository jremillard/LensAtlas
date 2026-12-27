"""US10955644B2/example-3: zoom lens, 20 elements, 102.57 to 394.21 mm, f/4.6 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d10, d25, d28, d30, d35
    1: (102.57, 4.6, 2.0, 72.0, 7.14, 30.11, 9.47, 32.51),
    2: (201.12, 5.03, 41.29, 32.71, 10.72, 24.85, 11.15, 32.5),
    3: (394.21, 5.78, 72.15, 1.5, 3.0, 29.68, 14.04, 32.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -3.39307e-06, 4.81854e-09, -2.42826e-12),
    24: (0.0, -1.43449e-05, -3.91171e-09, -6.32139e-12),
    25: (0.0, 2.71199e-06, -5.56805e-09, 5.29659e-12),
}  # fmt: skip


def rows(d5, d10, d25, d28, d30, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (110.146, 9.0, (1.48749, 70.23)),  # 1
        (-5329.944, 0.2, None),
        (95.949, 3.0, (1.834, 37.16)),
        (59.408, 11.8, (1.43875, 94.66)),
        (601.89, d5, None),  # 5
        (-1553.067, 2.0, (1.59349, 67)),
        (33.555, 6.0, (1.85478, 24.8)),
        (55.229, 3.31, None),
        (-127.893, 1.8, (1.788, 47.37)),
        (135.513, d10, None),  # 10
        (48.57, 6.51, (1.70154, 41.24)),
        (-611.019, 3.3, None),
        (34.258, 6.8, (1.497, 81.54)),
        (321.779, 2.5, None),
        (0.0, 2.03, None),  # 15: stop
        (-161.311, 2.0, (2.001, 29.13)),
        (27.417, 8.0, (1.497, 81.54)),
        (-108.979, 5.97, None),
        (-108.99, 3.68, (1.8, 29.84)),
        (-25.777, 1.15, (1.6968, 55.53)),  # 20
        (-320.517, 0.7, None),
        (-127.67, 1.15, (1.801, 34.97)),
        (68.128, 3.5, None),
        (25.918, 6.72, (1.61881, 63.85)),
        (-52.713, d25, None),  # 25
        (112.714, 1.0, (1.6968, 55.53)),
        (18.825, 2.05, (1.8081, 22.76)),
        (23.129, d28, None),
        (-169.801, 1.0, (1.7725, 49.6)),
        (46.489, d30, None),  # 30
        (98.622, 4.5, (1.8081, 22.76)),
        (-36.834, 0.77, None),
        (-48.261, 3.6, (1.84666, 23.78)),
        (-23.512, 1.5, (1.94595, 17.98)),
        (-96.087, d35, None),  # 35
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
