"""Zoom lens, 16 elements, 28.9 to 193.17 mm, f/3.58 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d13, d14, d18, d21, d24, d30
    1: (1.0, 8.27, 11.61, 14.49, 0.8, 1.8, 12.34, 39.77479),
    2: (21.7, 10.85, 4.8, 8.77, 3.19, 5.85, 6.41, 56.03591),
    3: (42.28, 15.61, 1.56, 1.46, 0.99, 6.89, 2.09, 74.2204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.21212e-06, -2.25771e-09, 8.60639e-12, -1.0553e-14),
    26: (0.0, -2.22453e-06, -2.75194e-08, 1.02088e-10, -5.33539e-13),
}  # fmt: skip


def rows(d5, d7, d13, d14, d18, d21, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (117.085, 2.0, 1.846659),  # 1
        (69.555, 10.59, 1.5924),
        (-400.829, 0.15, None),
        (58.695, 5.12, 1.712995),
        (110.569, d5, None),  # 5
        (116.203, 1.2, 1.772499),
        (24.948, d7, None),
        (-51.434, 1.1, 1.834807),
        (25.95, 0.67, None),
        (25.829, 4.42, 1.846659),  # 10
        (-52.258, 0.28, None),
        (-42.033, 1.1, 1.834807),
        (78.563, d13, None),
        (0.0, d14, None),
        (0.0, 0.3, None),  # 15
        (31.898, 1.0, 1.846659),
        (17.393, 5.26, 1.6393),
        (-57.523, d18, None),
        (24.876, 5.04, 1.48749),
        (-35.107, 1.0, 1.846659),  # 20
        (-439.995, d21, None),
        (-63.863, 3.51, 1.84666),
        (-17.08, 1.0, 1.772499),
        (62.417, d24, None),
        (101.234, 4.89, 1.583126),  # 25
        (-32.722, 0.15, None),
        (-215.499, 2.82, 1.51633),
        (-37.755, 5.2, None),
        (-17.384, 1.8, 1.846659),
        (-30.941, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
