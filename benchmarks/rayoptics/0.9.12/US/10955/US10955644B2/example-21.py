"""US10955644B2/example-21: zoom lens, 28 elements, 190.23 to 487.38 mm, f/5.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d10, d19, d21, d24
    1: (190.23, 5.69, 29.11, 75.02, 4.03, 11.57, 17.23),
    2: (298.42, 5.7, 61.87, 37.39, 8.9, 12.07, 16.73),
    3: (487.38, 5.69, 95.64, 1.5, 11.02, 5.5, 23.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -3.75524e-06, -2.17024e-09, -4.07174e-12),
    21: (0.0, 1.48614e-06, -2.09476e-09, -9.6541e-13),
}  # fmt: skip


def rows(d5, d10, d19, d21, d24):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (182.793, 8.9, (1.48749, 70.23)),  # 1
        (-773.063, 0.4, None),
        (128.644, 3.0, (1.72047, 34.71)),
        (80.92, 11.75, (1.43875, 94.66)),
        (398.021, d5, None),  # 5
        (288.158, 2.2, (1.48749, 70.23)),
        (42.798, 7.1, (1.84666, 23.78)),
        (53.816, 5.61, None),
        (-114.243, 1.8, (1.72916, 54.68)),
        (360.334, d10, None),  # 10
        (54.948, 7.25, (1.744, 44.78)),
        (4333.735, 0.73, None),
        (35.207, 9.32, (1.497, 81.54)),
        (-188.319, 2.53, (1.734, 51.47)),
        (31.337, 6.91, None),  # 15
        (73.418, 2.0, (1.85478, 24.8)),
        (36.736, 4.94, (1.497, 81.54)),
        (70.971, 4.37, None),
        (0.0, d19, None),  # 19: stop
        (33.391, 8.93, (1.497, 81.54)),  # 20
        (-71.853, d21, None),
        (2769.769, 1.0, (1.72916, 54.68)),
        (25.306, 2.0, (1.85478, 24.8)),
        (31.785, d24, None),
        (142.096, 1.2, (1.7552, 27.51)),  # 25
        (45.141, 2.9, None),
        (45.692, 4.2, (1.51633, 64.14)),
        (-49.767, 3.0, None),
        (118.585, 2.8, (1.85478, 24.8)),
        (-80.427, 1.0, (1.59282, 68.63)),  # 30
        (47.402, 1.84, None),
        (-101.774, 1.0, (1.7725, 49.6)),
        (45.971, 3.0, None),
        (46.082, 3.7, (1.673, 38.15)),
        (270.819, 6.0, None),  # 35
        (16.111, 5.52, (1.48749, 70.23)),
        (-84.774, 0.43, None),
        (52.118, 1.02, (1.497, 81.54)),
        (25.55, 2.21, None),
        (-98.115, 0.9, (1.881, 40.14)),  # 40
        (13.481, 6.59, (1.673, 38.15)),
        (-13.139, 0.9, (1.881, 40.14)),
        (22.295, 1.36, None),
        (33.953, 2.93, (1.738, 32.26)),
        (-86.5, 2.12, None),  # 45
        (40.511, 6.0, (1.74951, 35.33)),
        (-51.068, 1.5, (1.80518, 25.42)),
        (74.717, 28.65, None),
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
