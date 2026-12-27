"""US12405456B2/example-3: zoom lens, 23 elements, 24.72 to 101.96 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d24, d33, d35, d37, d42
    1: (24.72, 2.9, 0.8, 44.29, 20.71, 4.43, 2.11, 10.27, 11.85),
    2: (50.22, 2.9, 16.99, 21.72, 11.73, 7.45, 1.69, 8.21, 26.68),
    3: (101.96, 2.9, 35.41, 3.0, 0.78, 8.57, 3.52, 20.44, 22.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 3.89058e-06, 6.70856e-10, -1.58188e-12, 0.0),
    32: (0.0, 4.26123e-06, -9.76054e-09, -4.97564e-12, 0.0),
    33: (0.0, 1.08509e-05, -5.04108e-09, -2.02185e-12, 5.27144e-15),
    34: (0.0, -1.80819e-06, -1.877e-09, 3.87938e-13, 0.0),
    35: (0.0, 4.45032e-06, -4.27576e-09, 3.65399e-12, 0.0),
}  # fmt: skip


def rows(d8, d15, d24, d33, d35, d37, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-181.919, 1.7, (1.90043, 37.4)),  # 1
        (111.072, 3.71, None),
        (364.499, 5.59, (1.59522, 67.7)),
        (-177.536, 0.14, None),
        (154.743, 4.78, (1.755, 52.3)),  # 5
        (-870.763, 0.15, None),
        (84.502, 7.28, (1.755, 52.3)),
        (-367.735, d8, None),
        (-2513.905, 1.3, (1.72916, 54.7)),
        (27.941, 6.2, None),  # 10
        (-452.183, 1.2, (1.59522, 67.7)),
        (68.302, 2.86, None),
        (-147.63, 1.2, (1.497, 81.5)),
        (37.027, 4.02, (1.90043, 37.4)),
        (197.666, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (70.36, 3.19, (1.84666, 23.8)),
        (-1084.899, 0.6, None),
        (62.97, 1.2, (2.0509, 26.9)),
        (36.953, 6.53, (1.56732, 42.8)),  # 20
        (-87.66, 3.17, None),
        (-43.587, 0.05, (1.59022, 30.1)),
        (-46.864, 1.4, (1.7725, 49.6)),
        (3434.7, d24, None),
        (68.421, 7.75, (1.497, 81.5)),  # 25
        (-34.337, 1.19, (1.834, 37.2)),
        (94.819, 0.15, None),
        (45.071, 5.49, (1.497, 81.5)),
        (1775.19, 0.15, None),
        (38.956, 9.94, (1.497, 81.5)),  # 30
        (-94.914, 2.39, None),
        (78.62, 2.5, (1.854, 40.4)),
        (49.978, d33, None),
        (37.006, 8.81, (1.58313, 59.4)),
        (-88.576, d35, None),  # 35
        (123.459, 1.2, (2.001, 29.1)),
        (40.182, d37, None),
        (73.297, 8.72, (1.84666, 23.8)),
        (-41.34, 1.4, (1.60311, 60.6)),
        (49.128, 8.2, None),  # 40
        (-33.125, 1.4, (1.92286, 20.9)),
        (-59.144, d42, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
