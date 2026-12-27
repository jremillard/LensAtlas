"""US10222594B2/embodiment-3: zoom lens, 19 elements, 18.49 to 131.47 mm, f/3.6 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d28, d31, d33, d35
    1: (18.49, 3.6, 0.85, 19.79, 1.82, 3.58, 1.99, 9.07, 3.0, 6.98),
    2: (47.96, 5.29, 13.91, 7.38, 3.08, 2.31, 3.19, 7.87, 2.39, 23.88),
    3: (131.47, 5.88, 35.72, 1.77, 4.22, 1.18, 1.08, 9.98, 8.97, 25.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (0.0, 1.22222e-04, -1.4717e-07, 3.40622e-09, -3.8975e-11),
}  # fmt: skip


def rows(d5, d13, d19, d22, d28, d31, d33, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.879, 0.8, (1.90366, 31.3)),  # 1
        (41.106, 5.94, (1.497, 81.5)),
        (543.623, 0.15, None),
        (42.8, 4.62, (1.60311, 60.6)),
        (388.84, d5, None),  # 5
        (96.726, 0.8, (1.8515, 40.8)),
        (13.102, 5.37, None),
        (-42.584, 0.7, (1.816, 46.6)),
        (38.38, 0.18, None),
        (28.079, 4.83, (1.85478, 24.8)),  # 10
        (-23.418, 0.5, None),
        (-20.197, 0.65, (1.83481, 42.7)),
        (1034.192, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (18.341, 1.72, (1.56384, 60.7)),  # 15
        (134.844, 0.56, None),
        (14.201, 0.9, (2.001, 29.1)),
        (10.095, 3.97, (1.497, 81.5)),
        (-317.472, d19, None),
        (-29.361, 2.47, (1.90366, 31.3)),  # 20
        (-12.951, 0.5, (1.6968, 55.5)),
        (38.987, d22, None),
        (23.574, 4.51, (1.58913, 61.1)),
        (-23.063, 0.8, (1.84666, 23.8)),
        (381.35, 0.15, None),  # 25
        (16.862, 3.31, (1.58313, 59.4)),
        (-122.885, 0.17, None),
        (0.0, d28, None),
        (94.84, 1.28, (1.76182, 26.5)),
        (-67.463, 0.85, (1.6968, 55.5)),  # 30
        (17.348, d31, None),
        (-30.407, 0.65, (1.713, 53.9)),
        (-86.219, d33, None),
        (34.265, 3.5, (1.48749, 70.2)),
        (260.833, d35, None),  # 35
        (0.0, 1.0, (1.544, 60)),
        (0.0, 1.88, None),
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
print(json.dumps(out))
