"""Zoom lens, 13 elements, 1 to 18.778 mm, f/2.87 to 4.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d14, d19, d21, d24, d26
    1: (0.14, 7.357, 1.348, 0.397, 1.947, 1.526, 0.220326),
    2: (2.292, 3.804, 0.028, 1.903, 1.066, 2.408, 0.218661),
    3: (5.207, 1.447, 0.435, 2.506, 0.54, 2.933, 0.217706),
    4: (6.765, 0.774, 0.134, 2.807, 2.023, 1.45, 0.209106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.1697, -0.00820141, 0.000128802, -0.00110335, 0.00092558),
    22: (-2.0657, 0.000793996, 0.00281684, -0.00251941, 0.000803339),
}  # fmt: skip


def rows(d7, d13, d14, d19, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (12.315, 0.354, 1.90366),  # 1
        (6.572, 0.981, 1.497),
        (37.374, 0.037, None),
        (14.082, 0.315, 1.603),
        (28.007, 0.037, None),  # 5
        (6.613, 0.563, 1.603),
        (43.947, d7, None),
        (12.329, 0.136, 1.755),
        (1.589, 1.022, None),
        (-6.847, 0.112, 1.755),  # 10
        (4.35, 0.071, None),
        (3.047, 0.418, 1.92286),
        (9.548, d13, None),
        (0.0, d14, None),
        (2.723, 0.746, 1.618),  # 15
        (-6.505, 0.173, None),
        (2.177, 0.373, 1.603),
        (10.138, 0.112, 1.8061),
        (1.679, d19, None),
        (-4.663, 0.112, 1.7495),  # 20
        (-6.665, d21, None),
        (3.294, 0.468, 1.58913),
        (-3.997, 0.103, 1.92286),
        (-5.868, d24, None),
        (0.0, 0.267, 1.5168),  # 25
        (0.0, d26, None),  # 26
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
