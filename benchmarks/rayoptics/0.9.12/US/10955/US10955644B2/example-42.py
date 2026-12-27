"""US10955644B2/example-42: zoom lens, 28 elements, 190.06 to 486.94 mm, f/5.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d10, d21, d24, d26
    1: (190.06, 5.69, 27.63, 71.76, 11.42, 19.27, 3.19),
    2: (298.16, 5.69, 62.53, 36.87, 11.85, 17.86, 4.17),
    3: (486.94, 5.69, 97.9, 1.5, 5.5, 23.3, 5.08),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -3.77264e-06, -2.12851e-09, -2.70099e-12),
    21: (0.0, 1.21904e-06, -1.70217e-09, -7.92292e-13),
}  # fmt: skip


def rows(d5, d10, d21, d24, d26):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (181.127, 8.85, (1.48749, 70.23)),  # 1
        (-947.805, 0.4, None),
        (133.128, 3.0, (1.72047, 34.71)),
        (83.287, 11.68, (1.43875, 94.66)),
        (443.733, d5, None),  # 5
        (307.59, 2.2, (1.48749, 70.23)),
        (42.617, 7.5, (1.84666, 23.78)),
        (52.879, 7.8, None),
        (-104.85, 1.8, (1.72916, 54.68)),
        (674.298, d10, None),  # 10
        (54.532, 7.08, (1.744, 44.78)),
        (1357.445, 0.5, None),
        (31.27, 9.06, (1.497, 81.54)),
        (-380.692, 2.0, (1.734, 51.47)),
        (28.188, 3.96, None),  # 15
        (80.687, 2.0, (1.85478, 24.8)),
        (39.283, 5.01, (1.497, 81.54)),
        (87.4, 3.5, None),
        (0.0, 10.4, None),  # 19: stop
        (33.508, 7.5, (1.497, 81.54)),  # 20
        (-75.978, d21, None),
        (499.087, 1.0, (1.72916, 54.68)),
        (25.389, 2.0, (1.85478, 24.8)),
        (31.472, d24, None),
        (169.917, 1.2, (1.7552, 27.51)),  # 25
        (45.668, d26, None),
        (45.738, 4.2, (1.51633, 64.14)),
        (-58.203, 3.0, None),
        (140.081, 2.8, (1.85478, 24.8)),
        (-69.35, 1.0, (1.59282, 68.63)),  # 30
        (49.103, 1.95, None),
        (-86.784, 1.0, (1.7725, 49.6)),
        (51.657, 3.0, None),
        (48.308, 3.7, (1.673, 38.15)),
        (15364.863, 3.98, None),  # 35
        (16.111, 5.52, (1.48749, 70.23)),
        (-84.774, 0.43, None),
        (52.118, 1.02, (1.497, 81.54)),
        (25.55, 2.21, None),
        (-98.115, 0.9, (1.881, 40.14)),  # 40
        (13.481, 6.59, (1.673, 38.15)),
        (-13.139, 0.9, (1.881, 40.14)),
        (22.295, 1.36, None),
        (33.953, 2.93, (1.738, 32.26)),
        (-89.59, 4.15, None),  # 45
        (49.999, 6.0, (1.74951, 35.33)),
        (-43.225, 1.5, (1.8081, 22.76)),
        (105.758, 28.63, None),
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
