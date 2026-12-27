"""US12517333B2/example-5: zoom lens, 9 elements, 20.61 to 48.5 mm, f/4.63 to 6.49. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d13, d15, d18, d20
    1: (20.61, 4.63, 41.21, 4.86, 6.56, 9.48, 10.49),
    2: (33.7, 5.88, 15.16, 6.13, 8.2, 6.58, 20.91),
    3: (48.5, 6.49, 1.01, 7.4, 6.82, 6.69, 31.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.19088e-06, -4.23962e-08, 4.87158e-11, 2.634e-13, -6.28278e-16),
    4: (-179.037, 6.17666e-06, -5.09905e-08, 3.25197e-11, 3.67841e-13, -9.82139e-16),
    19: (0.0, -1.33629e-04, 9.73781e-08, 1.70352e-09, -1.81236e-11, 4.8154e-14),
    20: (0.0, -1.31273e-04, 3.10386e-07, 7.12932e-12, -5.06314e-12, 1.39234e-14),
}  # fmt: skip


def rows(d6, d13, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.208, 1.4, (1.63854, 55.4)),  # 1
        (19.361, 14.61, None),
        (-164.348, 2.8, (1.5311, 55.9)),
        (253.136, 0.15, None),
        (38.801, 2.51, (1.92286, 20.9)),  # 5
        (55.307, d6, None),
        (21.105, 4.44, (1.91082, 35.3)),
        (-157.113, 0.1, None),
        (-95.832, 4.01, (1.85451, 25.2)),
        (15.464, 0.27, None),  # 10
        (20.249, 2.55, (1.6393, 44.9)),
        (-54.619, 1.98, None),
        (0.0, d13, None),  # 13: stop
        (-20.018, 0.8, (1.83481, 42.7)),
        (-24.304, d15, None),  # 15
        (0.0, 5.38, None),
        (-79.509, 2.82, (1.497, 81.5)),
        (-23.407, d18, None),
        (106.844, 3.57, (1.5311, 55.9)),
        (35.485, d20, None),  # 20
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
