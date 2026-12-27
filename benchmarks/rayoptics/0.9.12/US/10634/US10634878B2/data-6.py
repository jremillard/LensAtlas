"""US10634878B2/data-6: zoom lens, 11 elements, 15.42 to 58 mm, f/2.06 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d10, d16, d18, d20, d22
    1: (15.42, 2.06, 0.88, 19.4, 4.01, 2.97, 1.99, 9.7, 7.44),
    2: (29.84, 3.0, 10.16, 9.56, 1.52, 4.92, 2.83, 19.24, 5.22),
    3: (58.0, 5.0, 18.49, 2.29, 0.49, 6.97, 3.46, 34.35, 1.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.84971e-05, 1.59907e-07, -2.77982e-10),
    7: (0.0, -1.34131e-05, 2.02566e-07, -1.82008e-10),
    11: (0.0, -2.7835e-05, -2.68313e-09, 2.42548e-10),
    12: (0.0, 2.05164e-05, 8.89926e-08, 0.0),
    20: (0.0, 1.54792e-05, -1.00363e-07, 4.84189e-10),
    21: (0.0, -2.50661e-05, 3.14979e-08, 0.0),
    22: (0.0, 2.92133e-05, -5.12449e-08, 2.44928e-10),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.404, 1.4, (1.92286, 18.9)),  # 1
        (33.168, 4.14, (1.804, 46.6)),
        (125.784, d3, None),
        (180.373, 0.85, (1.883, 40.8)),
        (15.819, 6.0, None),  # 5
        (-106.231, 1.0, (1.59349, 67)),
        (29.694, 0.3, None),
        (22.099, 2.32, (1.95906, 17.5)),
        (41.78, d9, None),
        (0.0, d10, None),  # 10: stop
        (15.387, 4.57, (1.804, 46.6)),
        (-99.467, 0.2, None),
        (21.029, 3.11, (1.883, 40.8)),
        (-65.437, 0.63, (2.00069, 25.5)),
        (11.045, 3.0, None),  # 15
        (0.0, d16, None),
        (62.396, 2.64, (1.804, 46.6)),
        (-20.4, d18, None),
        (-22.524, 0.7, (1.58144, 40.8)),
        (82.582, d20, None),  # 20
        (-63.845, 3.6, (1.5316, 55.8)),
        (-19.406, d22, None),
        (0.0, 1.33, (1.51633, 64.1)),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))
