"""US8922906B2/example-2: zoom lens, 25 elements, 29.542 to 77.106 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d16, d23, d25
    1: (29.542, 2.65, 1.0, 38.879, 15.932),
    2: (52.586, 2.65, 32.279, 10.368, 13.164),
    3: (77.106, 2.65, 48.391, 3.905, 3.515),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    17: (0.0, 4.7073044e-07, 4.2292257e-09, -5.7510268e-11, 4.9498498e-13, -2.5958644e-15, 8.3139756e-18, -1.5803235e-20, 1.6303214e-23, -6.9841776e-27),
}  # fmt: skip


def rows(d16, d23, d25):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (139.137, 2.3, (1.7725, 49.6)),  # 1
        (42.296, 16.98, None),
        (-73.159, 1.9, (1.83481, 42.73)),
        (443.485, 0.3, None),
        (111.851, 7.95, (1.80519, 25.46)),  # 5
        (-217.194, 1.997, None),
        (163.322, 4.52, (1.7552, 27.51)),
        (73.504, 13.0, (1.618, 63.33)),
        (-143.106, 16.649, None),
        (-199.99, 2.52, (1.90069, 37.12)),  # 10
        (79.362, 9.24, (1.497, 81.54)),
        (-127.268, 0.12, None),
        (147.381, 8.0, (1.618, 63.33)),
        (-98.149, 0.12, None),
        (77.431, 2.98, (1.834, 37.16)),  # 15
        (129.234, d16, None),
        (50.323, 3.0, (1.7552, 27.51)),
        (27.887, 7.25, None),
        (-98.271, 1.41, (1.43875, 94.93)),
        (33.679, 5.81, (1.80519, 25.46)),  # 20
        (226.867, 3.99, None),
        (-50.096, 1.0, (1.738, 32.26)),
        (-111.962, d23, None),
        (-50.394, 3.0, (1.43875, 94.93)),
        (-2009.494, d25, None),  # 25
        (0.0, 2.39, None),  # 26: stop
        (935.036, 2.9, (1.51823, 58.9)),
        (-92.148, 0.12, None),
        (47.865, 4.6, (1.84139, 24.56)),
        (-646.79, 0.12, None),  # 30
        (34.026, 7.24, (1.43875, 94.93)),
        (-74.173, 7.48, (1.90069, 37.12)),
        (33.882, 1.08, None),
        (30.186, 10.15, (1.497, 81.54)),
        (-49.919, 0.12, None),  # 35
        (50.373, 1.21, (1.84666, 23.78)),
        (16.918, 5.75, (1.51633, 64.14)),
        (779.953, 2.3, None),
        (-32.414, 1.21, (1.60342, 38.03)),
        (21.004, 9.47, (1.54451, 63.29)),  # 40
        (-21.004, 0.28, None),
        (-19.989, 1.1, (1.53172, 48.84)),
        (33.243, 5.23, None),
        (53.182, 4.95, (1.84139, 24.56)),
        (-81.814, 0.5, None),  # 45
        (0.0, 2.0, (1.51632, 64)),
        (0.0, 10.0, None),
        (0.0, 2.49, (1.51632, 64)),
        (0.0, 25.912, None),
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
