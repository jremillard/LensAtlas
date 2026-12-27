"""US8593735B2/example-5: zoom lens, 10 elements, 4.33 to 50.23 mm, f/3.16 to 6.56. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19
    1: (4.33, 3.16, 0.25, 11.81, 3.45, 2.96),
    2: (13.25, 5.42, 6.84, 5.23, 12.13, 2.0),
    3: (50.23, 6.56, 20.73, 0.5, 16.22, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.518, 0.0, 0.0, 0.0),
    14: (0.0, 4.89028e-04, 0.0, 0.0),
    17: (0.0, 2.59392e-03, 2.31576e-04, 5.71554e-05),
    19: (0.0, 5.24849e-04, -4.4563e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.153, 0.6, (1.84666, 23.78)),  # 1
        (15.747, 2.07, (1.6968, 55.53)),
        (55.881, 0.1, None),
        (30.86, 1.22, (1.83481, 42.71)),
        (70.088, d5, None),  # 5
        (65.046, 0.3, (1.883, 40.76)),
        (5.06, 2.57, None),
        (-17.94, 0.3, (1.883, 40.76)),
        (19.069, 0.1, None),
        (10.573, 1.43, (1.92286, 18.9)),  # 10
        (-305.006, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (4.152, 1.72, (1.58313, 59.38)),
        (-17.805, 0.1, None),
        (8.529, 1.15, (1.84666, 23.78)),  # 15
        (20.0, 1.08, (2.00178, 19.32)),
        (3.959, d17, None),
        (-139.8, 1.8, (1.52542, 55.78)),
        (-8.126, d19, None),
        (0.0, 0.3, (1.54771, 62.84)),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
