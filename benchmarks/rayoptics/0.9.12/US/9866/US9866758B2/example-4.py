"""US9866758B2/example-4: zoom lens, 14 elements, 3.5 to 290 mm, f/3.5 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d21, d23, d26
    1: (3.5, 3.5, 0.75, 30.05, 18.3, 2.85, 2.78, 7.99),
    2: (11.9, 4.5, 7.09, 8.72, 7.01, 4.84, 13.78, 15.08),
    3: (290.0, 8.0, 77.1, 0.4, 0.1, 10.52, 32.03, 4.04),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.03281e-05, -1.16931e-06, 2.72666e-08),
    9: (0.0, 2.85558e-05, -1.41978e-07, 2.30781e-08),
    15: (-0.929056, -9.1115e-06, 1.01972e-06, 5.95456e-10),
    16: (0.0, 9.46308e-06, 1.26825e-06, -7.01837e-09),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (101.987, 1.45, (1.83481, 42.7)),  # 1
        (53.718, 6.5, (1.43875, 94.9)),
        (-181.248, 0.05, None),
        (46.194, 4.0, (1.43875, 94.9)),
        (188.26, d5, None),  # 5
        (-1025.728, 0.75, (1.883, 40.8)),
        (8.663, 3.37, None),
        (43.663, 0.6, (1.85135, 40.1)),
        (18.529, 2.05, None),
        (-48.583, 0.6, (2.001, 29.1)),  # 10
        (48.583, 0.1, None),
        (22.217, 2.35, (1.95906, 17.5)),
        (-86.221, d13, None),
        (0.0, d14, None),  # 14: stop
        (10.201, 3.1, (1.55332, 71.7)),  # 15
        (-50.621, 1.23, None),
        (26.333, 0.6, (1.804, 46.6)),
        (10.745, 0.28, None),
        (12.455, 0.6, (2.001, 29.1)),
        (8.803, 3.5, (1.497, 81.5)),  # 20
        (-42.505, d21, None),
        (36.866, 0.7, (1.48749, 70.2)),
        (12.924, d23, None),
        (20.96, 2.65, (1.883, 40.8)),
        (-23.939, 0.5, (2.00069, 25.5)),  # 25
        (182.039, d26, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
print(json.dumps(out))
