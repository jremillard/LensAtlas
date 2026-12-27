"""US9995916B2/table-25: zoom lens, 15 elements, 8.248 to 232.475 mm, f/1.44 to 4.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d15, d18, d23, d26
    1: (8.248, 1.44, 1.0, 49.92, 20.407, 5.027, 3.546),
    2: (45.003, 3.5, 30.715, 20.205, 7.286, 7.103, 14.591),
    3: (232.475, 4.84, 48.694, 2.226, 5.262, 2.0, 21.719),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.44395, -3.7553e-06, 1.6776e-09, -1.1755e-11, -4.7616e-13),
    18: (-0.90227, 6.0989e-06, 1.4081e-08, -1.1203e-10, -2.1786e-13),
    19: (-1.0198, 3.3559e-06, 2.4007e-08, 6.7834e-11, -3.6724e-13),
    20: (-2.8358, 2.5316e-05, -1.1141e-08, 1.0551e-11, -3.0114e-13),
    27: (5.4465, -2.941e-04, 1.6163e-06, -1.0374e-07, 8.4616e-16),
    28: (-10.0, -4.3502e-04, 3.9455e-06, -1.0391e-07, 7.5032e-10),
}  # fmt: skip


def rows(d7, d15, d18, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.064, 2.0, (2.001, 29.13)),  # 1
        (58.681, 6.668, (1.497, 81.61)),
        (3655.953, 0.2, None),
        (57.616, 5.585, (1.497, 81.61)),
        (311.21, 0.2, None),  # 5
        (69.678, 3.505, (1.7292, 54.67)),
        (139.139, d7, None),
        (107.306, 1.2, (2.001, 29.13)),
        (14.458, 5.983, None),
        (-40.267, 1.0, (1.7292, 54.67)),  # 10
        (53.086, 0.3, None),
        (26.119, 5.007, (1.9459, 17.98)),
        (-36.904, 0.3, None),
        (-30.984, 1.0, (2.001, 29.13)),
        (68.86, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (21.95, 4.087, (1.4971, 81.56)),
        (56.1, d18, None),
        (21.853, 6.943, (1.5831, 59.46)),
        (-70.247, 0.2, None),  # 20
        (29.801, 1.5, (2.001, 29.13)),
        (13.238, 9.146, (1.497, 81.61)),
        (-31.38, d23, None),
        (143.091, 2.915, (1.9212, 23.96)),
        (-16.277, 1.0, (1.9108, 35.25)),  # 25
        (14.975, d26, None),
        (-100.0, 2.707, (1.4971, 81.56)),
        (-18.672, 4.0, None),
        (0.0, 2.654, (1.5168, 64.2)),
        (0.0, 1.0, None),  # 30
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
