"""US7911708B2/example-9: zoom lens, 10 elements, 5.2 to 35 mm, f/3 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.2, 3.0, 0.72531, 7.93142, 3.15712, 2.90657),
    2: (15.0, 4.4, 12.13516, 2.20666, 1.81415, 9.93463),
    3: (35.0, 6.1, 22.53601, 0.64475, 11.91646, 8.67126),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (11.0079, 2.1471e-04, -2.4216e-06, 0.0, 0.0),
    9: (-100.0, 1.0333e-03, 6.0249e-05, -6.6054e-06, 3.2616e-07),
    11: (-0.4939, 1.79e-04, 1.9855e-05, 0.0, 0.0),
    15: (-100.0, 3.24e-04, 1.5467e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.7945, 0.8, (1.902, 25.1)),  # 1
        (16.1307, 3.4, (1.6172, 54)),
        (143.7476, d3, None),
        (20.0988, 0.7, (1.85135, 40.1)),
        (4.8159, 3.0, None),  # 5
        (-7.0561, 0.6, (1.755, 52.29)),
        (15.9179, 0.3, None),
        (6.9706, 1.4, (1.82114, 24.06)),
        (69.0406, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (4.7796, 1.5, (1.76802, 49.23)),
        (12.8665, 0.1, None),
        (7.8084, 0.8, (1.90366, 31.31)),
        (2.9041, 2.9, (1.59201, 67.05)),
        (-20.5387, 0.3, None),  # 15
        (0.0, 0.7, None),
        (13.1655, 0.6, (1.883, 40.77)),
        (7.6286, d18, None),
        (10.9258, 1.1, (1.5168, 64.12)),
        (24.3105, d20, None),  # 20
        (0.0, 0.8, (1.5168, 64.12)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.12)),
        (0.0, 0.406198, None),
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
