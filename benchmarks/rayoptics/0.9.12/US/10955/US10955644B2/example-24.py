"""US10955644B2/example-24: zoom lens, 22 elements, 152.91 to 391.85 mm, f/4.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d10, d21, d24
    1: (152.91, 4.59, 36.83, 70.96, 9.12, 18.94),
    2: (239.86, 4.59, 71.65, 36.14, 10.21, 17.85),
    3: (391.85, 4.59, 106.29, 1.5, 5.5, 22.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -2.24329e-06, -4.35396e-10, -1.10031e-12),
    21: (0.0, 1.30113e-06, 8.50844e-10, -1.9225e-12),
}  # fmt: skip


def rows(d5, d10, d21, d24):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (194.065, 9.85, (1.48749, 70.23)),  # 1
        (-778.121, 0.5, None),
        (138.752, 3.02, (1.72047, 34.71)),
        (86.349, 11.0, (1.43875, 94.66)),
        (451.416, d5, None),  # 5
        (1708.735, 2.1, (1.48749, 70.23)),
        (41.306, 3.9, (1.76182, 26.52)),
        (70.524, 4.24, None),
        (-152.174, 1.8, (1.72916, 54.68)),
        (145.23, d10, None),  # 10
        (57.513, 5.88, (1.762, 40.1)),
        (672.799, 0.5, None),
        (41.225, 9.09, (1.497, 81.54)),
        (-206.918, 1.85, (1.6968, 55.53)),
        (39.441, 11.47, None),  # 15
        (66.153, 1.8, (1.85478, 24.8)),
        (33.576, 5.82, (1.43875, 94.66)),
        (272.014, 4.49, None),
        (0.0, 5.63, None),  # 19: stop
        (34.063, 9.6, (1.497, 81.54)),  # 20
        (-152.652, d21, None),
        (262.523, 1.0, (1.788, 47.37)),
        (31.024, 2.0, (1.85478, 24.8)),
        (33.34, d24, None),
        (113.031, 1.0, (1.90366, 31.32)),  # 25
        (42.201, 4.0, (1.48749, 70.23)),
        (-62.511, 3.0, None),
        (164.301, 2.7, (1.85478, 24.8)),
        (-74.587, 0.9, (1.43875, 94.66)),
        (27.258, 2.16, None),  # 30
        (-52.68, 0.9, (1.7725, 49.6)),
        (56.754, 3.0, None),
        (45.177, 3.3, (1.6727, 32.1)),
        (-145.682, 30.0, None),
        (37.806, 6.0, (1.738, 32.33)),  # 35
        (-43.946, 1.5, (1.8081, 22.76)),
        (80.933, 28.8, None),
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
