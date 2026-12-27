"""US10955644B2/example-37: zoom lens, 22 elements, 123 to 391.98 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d10, d19, d21, d24
    1: (123.0, 4.08, 15.72, 98.4, 5.35, 10.37, 20.04),
    2: (230.02, 4.08, 57.84, 38.58, 10.55, 13.14, 17.28),
    3: (391.98, 4.08, 95.06, 1.5, 9.9, 5.5, 24.92),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -3.23418e-06, -1.47108e-09, -4.13399e-12),
    21: (0.0, 9.79393e-07, -1.46072e-09, -1.78826e-12),
}  # fmt: skip


def rows(d5, d10, d19, d21, d24):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (181.897, 10.0, (1.48749, 70.23)),  # 1
        (-674.479, 0.4, None),
        (127.85, 3.18, (1.72047, 34.71)),
        (79.056, 11.92, (1.43875, 94.66)),
        (372.544, d5, None),  # 5
        (325.364, 2.2, (1.48749, 70.23)),
        (42.832, 7.5, (1.84666, 23.78)),
        (56.004, 5.41, None),
        (-114.233, 1.8, (1.72916, 54.68)),
        (291.883, d10, None),  # 10
        (55.547, 8.0, (1.744, 44.78)),
        (8009.089, 2.96, None),
        (36.712, 9.36, (1.497, 81.54)),
        (-145.681, 3.39, (1.734, 51.47)),
        (31.298, 2.89, None),  # 15
        (63.371, 2.0, (1.85478, 24.8)),
        (34.377, 5.49, (1.497, 81.54)),
        (92.475, 3.5, None),
        (0.0, d19, None),  # 19: stop
        (34.323, 8.05, (1.497, 81.54)),  # 20
        (-81.95, d21, None),
        (2288.34, 1.09, (1.72916, 54.68)),
        (28.803, 2.0, (1.85478, 24.8)),
        (33.789, d24, None),
        (76.985, 1.2, (1.801, 34.97)),  # 25
        (29.222, 2.9, None),
        (31.416, 4.2, (1.51633, 64.14)),
        (-46.497, 3.0, None),
        (348.043, 2.8, (1.85478, 24.8)),
        (-57.901, 1.0, (1.59282, 68.63)),  # 30
        (44.647, 6.5, None),
        (-85.929, 1.0, (1.7725, 49.6)),
        (33.687, 3.0, None),
        (40.033, 3.7, (1.673, 38.15)),
        (119.042, 10.5, None),  # 35
        (41.69, 6.0, (1.738, 32.26)),
        (-36.127, 1.5, (1.8081, 22.76)),
        (1705.348, 26.75, None),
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
