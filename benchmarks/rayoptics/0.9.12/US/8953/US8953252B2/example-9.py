"""US8953252B2/example-9: zoom lens, 8 elements, 4.49 to 20.8 mm, f/3.52 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d4, d10, d15, d17
    1: (4.49, 3.52, 0.3, 10.4, 3.63, 3.97),
    2: (12.54, 5.62, 5.21, 3.86, 11.92, 2.6),
    3: (34.72, 6.65, 15.46, 0.1, 15.33, 3.0),
    4: (7.91, 4.8, 0.7, 5.78, 8.98, 2.92),
    5: (20.8, 6.6, 9.89, 2.16, 15.32, 2.05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.31725e-04, -4.10376e-06, 1.0054e-06),
    10: (0.0, -6.48304e-04, 0.0, 0.0),
    12: (0.0, -2.41763e-03, -3.10146e-04, 0.0),
    15: (0.0, 2.33359e-03, 0.0, 0.0),
    17: (0.0, 6.5629e-04, -1.2377e-05, 0.0),
}  # fmt: skip


def rows(d4, d10, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.541, 0.7, (1.68893, 31.07)),  # 1
        (10.3, 0.1, None),
        (10.485, 2.92, (1.51633, 64.14)),
        (-169.159, d4, None),
        (-95.893, 0.29, (1.788, 47.37)),  # 5
        (5.013, 1.71, None),
        (100.387, 0.6, (1.53071, 55.69)),
        (5.919, 0.1, None),
        (6.185, 1.67, (1.63493, 23.9)),
        (48.074, d10, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (3.33, 1.34, (1.58313, 59.38)),
        (-14.627, 0.1, None),
        (6.917, 0.7, (1.63493, 23.9)),
        (2.732, d15, None),  # 15
        (-60.284, 1.25, (1.53071, 55.69)),
        (-9.547, d17, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 20
        (0.0, 0.53, None),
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
