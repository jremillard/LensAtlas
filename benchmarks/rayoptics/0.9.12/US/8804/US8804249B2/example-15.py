"""US8804249B2/example-15: zoom lens, 9 elements, 5.06 to 19.43 mm, f/2 to 3.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16, d18
    1: (5.06, 2.0, 0.3, 18.48, 2.0, 4.59, 2.18),
    2: (9.82, 2.31, 5.3, 7.11, 3.14, 4.82, 4.22),
    3: (19.43, 3.13, 9.32, 1.44, 10.49, 2.8, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -3.04097e-04, 2.44348e-06, -3.88587e-07),
    11: (0.0, 5.83875e-05, 2.41183e-06, -3.46382e-07),
    15: (0.0, 2.16233e-04, -6.69265e-06, 3.07916e-07),
    17: (0.0, -4.34037e-04, 1.05542e-06, -6.59403e-08),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.721, 2.1, (1.497, 81.54)),  # 1
        (-124.956, d2, None),
        (1203.804, 0.4, (1.883, 40.76)),
        (7.349, 3.1, None),
        (-19.235, 0.4, (1.883, 40.76)),  # 5
        (299.582, 0.2, None),
        (22.22, 1.45, (1.92286, 18.9)),
        (-69.837, d8, None),
        (0.0, 0.1, None),  # 9: stop
        (9.0, 2.3, (1.58313, 59.38)),  # 10
        (-15.837, 0.2, None),
        (6.5, 2.0, (1.883, 40.76)),
        (146.23, 0.4, (1.8081, 22.76)),
        (4.124, d14, None),
        (-10.683, 0.4, (1.497, 81.54)),  # 15
        (-288.659, d16, None),
        (7.732, 2.3, (1.52542, 55.78)),
        (-32.661, d18, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
