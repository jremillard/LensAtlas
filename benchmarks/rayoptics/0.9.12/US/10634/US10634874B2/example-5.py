"""US10634874B2/example-5: zoom lens, 24 elements, 7.87 to 174.28 mm, f/1.87 to 2.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d12, d21, d24, d32
    1: (7.87, 1.87, 0.86, 50.73, 8.9, 36.48),
    2: (56.57, 1.87, 44.61, 3.13, 12.66, 36.57),
    3: (174.28, 2.76, 53.48, 4.03, 1.35, 38.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.938418e-08, -1.5918442e-12, 9.3153723e-15, -2.3561898e-18),
    13: (0.0, 4.8657388e-06, -1.5444656e-08, 1.1417185e-10, -3.4831396e-13),
}  # fmt: skip


def rows(d12, d21, d24, d32):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-162.1297, 2.0, (1.8061, 33.27)),  # 1
        (192.2582, 2.4586, None),
        (258.571, 10.3348, (1.43387, 95.18)),
        (-189.5293, 0.12, None),
        (339.7611, 7.646, (1.43875, 94.66)),  # 5
        (-238.6476, 7.38, None),
        (144.4905, 7.8214, (1.43387, 95.18)),
        (-521.5618, 0.12, None),
        (129.4287, 8.9486, (1.53775, 74.7)),
        (-329.672, 0.6, None),  # 10
        (56.3619, 4.8853, (1.6968, 55.53)),
        (86.6646, d12, None),
        (65.3016, 0.9, (2.001, 29.13)),
        (14.0134, 5.9191, None),
        (-47.9056, 0.72, (1.8485, 43.79)),  # 15
        (63.8057, 6.5333, (1.84666, 23.78)),
        (-13.9693, 0.72, (1.95375, 32.32)),
        (556.377, 0.1821, None),
        (36.7697, 2.8346, (1.84666, 23.78)),
        (-424.6891, 0.72, (1.8485, 43.79)),  # 20
        (143.8806, d21, None),
        (-27.5552, 0.745, (1.834, 37.34)),
        (47.5569, 2.0184, (1.95906, 17.47)),
        (-783.3083, d24, None),
        (0.0, 2.9563, None),  # 25: stop
        (-147.8722, 3.7251, (1.58913, 61.13)),
        (-32.3745, 0.12, None),
        (334.8956, 2.0533, (1.80518, 25.42)),
        (-153.363, 0.12, None),
        (47.1075, 5.9897, (1.5168, 64.2)),  # 30
        (-47.1461, 1.0, (1.95375, 32.32)),
        (23860.1709, d32, None),
        (-1304.4831, 4.7639, (1.6727, 32.1)),
        (-51.2599, 2.0584, None),
        (36.8696, 5.2426, (1.48749, 70.24)),  # 35
        (-63.6002, 1.0, (1.95375, 32.32)),
        (30.31, 1.184, None),
        (33.2425, 8.3232, (1.53775, 74.7)),
        (-25.1525, 1.0, (1.8707, 40.73)),
        (-86.6915, 2.0474, None),  # 40
        (83.3236, 5.0177, (1.58144, 40.75)),
        (-44.6997, 0.2, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 4.9355, None),
        (0.0, 33.0, (1.60859, 46.44)),  # 45
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.5046, None),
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
