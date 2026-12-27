"""US11635601B2/example-3: zoom lens, 17 elements, 45.9 to 97.87 mm, f/4.1 to 4.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d3, d12, d28
    1: (45.9, 4.1, 1.76, 20.27, 4.0),
    2: (63.76, 4.1, 10.6, 12.98, 13.71),
    3: (97.87, 4.11, 25.23, 5.26, 25.08),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.0, 1.9389227e-06, -1.0936623e-09, -4.9722754e-12, 2.0921291e-15, 1.9953353e-18, -1.5788769e-20, 1.8950403e-22),
    7: (0.0, 1.5018373e-06, -2.1549402e-09, -1.9791881e-12, -4.4620849e-15, -1.4705575e-18, 3.4222076e-20, 1.6863107e-22),
    14: (0.0, -4.5766087e-06, -1.2530587e-09, 2.4939046e-12, 1.5248846e-15, -8.5201115e-18, -1.383771e-19, 9.5813326e-22),
    15: (0.0, 2.8909029e-06, 2.5271875e-09, 2.1817037e-13, 1.1813508e-15, 4.6607585e-18, -5.2083849e-20, 5.1597088e-22),
    19: (0.0, 1.379413e-06, 7.3315101e-09, -2.6201367e-11, 4.0628672e-14, 7.7434988e-16, -5.4157443e-18, 9.8930485e-21),
}  # fmt: skip


def rows(d3, d12, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.0536, 2.33, (1.91082, 35.25)),  # 1
        (39.7828, 11.0, (1.6516, 58.55)),
        (463.2602, d3, None),
        (171.72, 1.4, (2.00069, 25.46)),
        (30.1989, 8.05, None),  # 5
        (-86.0207, 5.26, (1.58313, 59.38)),
        (-42.3231, 0.3, None),
        (-42.9184, 1.49, (1.48749, 70.24)),
        (31.5106, 6.63, (1.84666, 23.78)),
        (-202.8157, 9.68, None),  # 10
        (-45.8497, 1.05, (1.6779, 55.34)),
        (0.0, d12, None),
        (0.0, 3.91, None),  # 13: stop
        (35.4312, 5.8, (1.6935, 53.2)),
        (-90.6432, 3.48, None),  # 15
        (-208.2768, 1.21, (1.6727, 32.1)),
        (23.8723, 7.83, (1.43875, 94.66)),
        (-55.525, 2.05, None),
        (-95.8702, 0.8, (1.62426, 23.43)),
        (-65.1441, 1.7, (1.48749, 70.24)),  # 20
        (51.1806, 3.5, None),
        (33.0677, 8.89, (1.497, 81.54)),
        (-42.9759, 1.59, None),
        (-321.3782, 1.28, (1.65412, 39.68)),
        (90.9909, 3.16, (1.53172, 48.84)),  # 25
        (-186.8253, 16.64, None),
        (-19.0148, 1.2, (1.90043, 37.37)),
        (-37.1243, d28, None),
        (-75.8769, 4.0, (2.00272, 19.32)),
        (-50.9735, 23.94, None),  # 30
        (0.0, 3.2, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
