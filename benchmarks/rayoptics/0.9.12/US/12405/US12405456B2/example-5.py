"""US12405456B2/example-5: zoom lens, 21 elements, 15.45 to 58.2 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d8, d16, d25, d30, d35
    1: (15.45, 2.9, 0.8, 27.48, 14.75, 2.62, 2.6),
    2: (30.0, 2.9, 12.86, 15.42, 4.45, 1.54, 13.97),
    3: (58.2, 2.9, 25.8, 2.48, 0.78, 5.64, 13.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 8.09779e-06, -1.18636e-08, 6.70206e-11, 0.0),
    28: (0.0, -2.83986e-05, -4.36898e-08, -1.47706e-10, 0.0),
    33: (0.0, 7.39408e-06, 5.64098e-08, 1.50619e-10, -4.36865e-13),
}  # fmt: skip


def rows(d8, d16, d25, d30, d35):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-8741.959, 1.4, (2.001, 29.1)),  # 1
        (77.425, 2.07, None),
        (132.828, 5.55, (1.48749, 70.2)),
        (-278.544, 0.15, None),
        (81.695, 4.36, (1.72916, 54.7)),  # 5
        (698.842, 0.15, None),
        (52.27, 5.59, (1.72916, 54.7)),
        (496.392, d8, None),
        (231.928, 0.9, (1.804, 46.6)),
        (19.761, 4.24, None),  # 10
        (-78.088, 0.8, (1.59282, 68.6)),
        (53.314, 3.2, None),
        (-27.41, 0.8, (1.497, 81.5)),
        (57.444, 2.55, None),
        (69.921, 2.53, (1.85025, 30.1)),  # 15
        (-72.259, d16, None),
        (0.0, 1.0, None),  # 17: stop
        (104.572, 2.48, (1.84666, 23.8)),
        (-84.594, 0.6, None),
        (55.992, 1.0, (1.90043, 37.4)),  # 20
        (31.491, 4.61, (1.497, 81.5)),
        (-70.253, 3.02, None),
        (-28.727, 0.05, (1.59022, 30.1)),
        (-29.778, 0.8, (1.80518, 25.4)),
        (-100.17, d25, None),  # 25
        (18.384, 6.47, (1.497, 81.5)),
        (-138.084, 2.89, None),
        (35.239, 2.0, (1.854, 40.4)),
        (12.971, 8.26, (1.53775, 74.7)),
        (-46.153, d30, None),  # 30
        (168.469, 0.8, (1.6968, 55.5)),
        (16.983, 3.73, None),
        (31.76, 0.05, (1.59022, 30.1)),
        (29.014, 3.06, (1.59551, 39.2)),
        (123.379, d35, None),  # 35
        (-344.548, 7.53, (1.90366, 31.3)),
        (-18.233, 1.2, (1.84666, 23.8)),
        (-96.734, 11.9, None),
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
