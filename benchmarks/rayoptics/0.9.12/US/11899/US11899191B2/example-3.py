"""US11899191B2/example-3: zoom lens, 27 elements, 18.01 to 45.01 mm, f/1.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, d16, d23, d26, d32
    1: (18.01, 1.51, 1.01, 44.6, 0.16, 25.1),
    2: (38.01, 1.51, 53.06, 5.77, 3.42, 8.62),
    3: (45.01, 1.51, 62.37, 1.96, 1.46, 5.09),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.99591e-09, 5.12355e-11, -1.64561e-14),
    10: (0.0, -1.06083e-08, -1.40632e-11, 3.3266e-15),
    28: (0.0, -1.54169e-06, 1.56757e-10, -9.78365e-13),
}  # fmt: skip


def rows(d16, d23, d26, d32):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (154.993, 2.0, (1.755, 52.3)),  # 1
        (54.96, 12.17, None),
        (221.969, 3.0, (1.64, 60.1)),
        (87.675, 8.7, None),
        (3110.287, 1.5, (1.755, 52.3)),  # 5
        (166.565, 18.52, None),
        (-103.457, 2.4, (1.883, 40.8)),
        (637.276, 6.24, (1.85478, 24.8)),
        (-202.125, 5.29, None),
        (201.625, 15.46, (1.6779, 55.3)),  # 10
        (-97.682, 0.3, None),
        (178.136, 2.5, (1.85478, 24.8)),
        (68.147, 16.24, (1.59522, 67.7)),
        (-300.692, 0.2, None),
        (108.984, 5.82, (1.76385, 48.5)),  # 15
        (386.481, d16, None),
        (78.757, 1.5, (1.76385, 48.5)),
        (43.661, 6.19, None),
        (610.945, 1.5, (1.53775, 74.7)),
        (42.76, 5.99, (1.84666, 23.8)),  # 20
        (79.21, 13.38, None),
        (-56.463, 1.5, (1.883, 40.8)),
        (-114.05, d23, None),
        (-92.895, 2.18, (1.89286, 20.4)),
        (-62.9, 1.5, (1.801, 35)),  # 25
        (-3507.3, d26, None),
        (0.0, 0.99, None),  # 27: stop
        (1792.855, 2.54, (1.76385, 48.5)),
        (-146.735, 0.2, None),
        (63.401, 5.27, (1.816, 46.6)),  # 30
        (124.169, 1.5, (1.7888, 28.4)),
        (219.651, d32, None),
        (1503.266, 1.5, (1.89286, 20.4)),
        (49.601, 8.82, (1.43875, 94.9)),
        (-150.004, 0.2, None),  # 35
        (127.113, 4.15, (1.90525, 35)),
        (-352.747, 4.48, None),
        (61.348, 9.35, (1.89286, 20.4)),
        (-77.368, 1.3, (1.79952, 42.2)),
        (-247.553, 2.7, None),  # 40
        (2085.046, 1.3, (1.85478, 24.8)),
        (27.003, 3.43, (1.816, 46.6)),
        (34.999, 2.58, None),
        (59.944, 13.35, (1.816, 46.6)),
        (-26.611, 1.3, (1.85478, 24.8)),  # 45
        (-246.393, 39.0, None),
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
