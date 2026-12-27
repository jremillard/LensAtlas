"""US10955644B2/example-9: zoom lens, 28 elements, 189.7 to 490.47 mm, f/5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d22, d24
    1: (189.7, 5.71, 47.71, 55.34, 7.84, 14.96, 5.07),
    2: (305.19, 5.71, 74.73, 28.32, 8.4, 11.03, 8.44),
    3: (490.47, 5.71, 100.26, 2.79, 3.87, 16.05, 7.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.49186e-06, 3.68488e-09, -6.55574e-12, 2.24053e-14),
    14: (0.0, 4.08165e-06, 4.62924e-09, -6.75584e-12, 2.62846e-14),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (134.303, 12.49, (1.48749, 70.23)),  # 1
        (4713.154, 0.2, None),
        (125.063, 3.0, (1.673, 38.15)),
        (70.036, 16.94, (1.43875, 94.66)),
        (490.913, d5, None),  # 5
        (-1224.194, 3.76, (1.84666, 23.78)),
        (-96.069, 1.6, (1.48749, 70.23)),
        (48.344, 2.91, (1.8061, 33.27)),
        (61.926, 7.34, None),
        (-84.876, 1.5, (1.83481, 42.71)),  # 10
        (163.805, d11, None),
        (0.0, 1.8, None),  # 12: stop
        (63.026, 6.29, (1.497, 81.54)),
        (-118.473, 2.99, None),
        (-878.167, 1.5, (1.84666, 23.78)),  # 15
        (83.578, 10.13, (1.59282, 68.63)),
        (-116.921, 0.2, None),
        (66.106, 7.19, (1.497, 81.54)),
        (-56.691, d19, None),
        (980.005, 1.5, (1.7432, 49.29)),  # 20
        (21.425, 2.95, (1.80518, 25.42)),
        (32.721, d22, None),
        (52.574, 1.4, (1.7725, 49.6)),
        (35.488, d24, None),
        (-133.222, 2.47, (1.43875, 94.66)),  # 25
        (-38.532, 1.08, None),
        (74.653, 2.45, (1.85478, 24.8)),
        (-163.855, 0.9, (1.59282, 68.63)),
        (40.205, 2.06, None),
        (-120.987, 0.9, (1.7725, 49.6)),  # 30
        (54.572, 5.78, None),
        (40.338, 3.03, (1.62299, 58.16)),
        (460.286, 1.92, None),
        (23.197, 5.24, (1.54072, 47.23)),
        (296.376, 0.3, None),  # 35
        (25.397, 4.64, (1.60342, 38.03)),
        (-1327.79, 1.15, (1.90366, 31.32)),
        (17.767, 9.85, None),
        (-52.478, 0.95, (1.883, 40.76)),
        (15.554, 6.4, (1.72047, 34.71)),  # 40
        (-19.97, 0.95, (1.883, 40.76)),
        (56.959, 0.54, None),
        (42.736, 6.01, (1.6134, 44.27)),
        (-35.48, 1.93, None),
        (36.411, 8.38, (1.61293, 37)),  # 45
        (-90.002, 1.3, (1.92286, 20.88)),
        (103.304, 29.14, None),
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
