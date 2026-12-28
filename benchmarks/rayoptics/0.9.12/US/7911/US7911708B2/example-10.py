"""US7911708B2/example-10: zoom lens, 10 elements, 5.2 to 29.75 mm, f/3 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20
    1: (5.2, 3.0, 0.59589, 8.5553, 2.23474, 3.70791),
    2: (15.0, 4.4, 11.48771, 2.69871, 0.85659, 10.12128),
    3: (29.75, 6.1, 18.95438, 1.0006, 4.6716, 12.07483),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (11.3059, 2.7867e-04, -3.5879e-06, 0.0, 0.0),
    9: (-100.0, 2.0619e-03, 3.6937e-05, -6.4402e-06, 3.2643e-07),
    11: (-1.1345, 6.8349e-04, 1.9582e-05, 0.0, 0.0),
    15: (-100.0, -1.4616e-04, 9.3839e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.5789, 0.8, (1.92286, 20.88)),  # 1
        (17.2074, 3.4, (1.754999, 52.32)),
        (76.8562, d3, None),
        (21.0921, 0.7, (1.85135, 40.1)),
        (4.8, 3.0, None),  # 5
        (-7.5984, 0.6, (1.755, 52.29)),
        (16.2867, 0.3, None),
        (6.106, 1.4, (1.82114, 24.06)),
        (24.9329, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (5.3286, 1.5, (1.76802, 49.23)),
        (13.9187, 0.1, None),
        (6.5274, 0.8, (1.90366, 31.31)),
        (2.8407, 2.9, (1.59201, 67.05)),
        (-19.07, 0.3, None),  # 15
        (0.0, 0.7, None),
        (17.8368, 0.6, (1.883, 40.77)),
        (7.3901, d18, None),
        (23.7123, 1.1, (1.5168, 64.12)),
        (-45.6751, d20, None),  # 20
        (0.0, 0.8, (1.5168, 64.12)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.12)),
        (0.0, 0.406302, None),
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
