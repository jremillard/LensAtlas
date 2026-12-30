"""Zoom lens, 14 elements, 7.4 to 49.93 mm, f/2.45 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d13, d22, d27
    1: (1.5, 21.74, 3.68, 7.869423),
    2: (22.11, 7.07, 18.43, 8.017),
    3: (33.24, 2.62, 27.59, 5.863777),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-5.22197, 6.2067e-05, -2.94467e-07, -2.08546e-09, -1.581298e-10),
    11: (1.69413, -5.28431e-06, -2.59025e-07, -1.09156e-08, -2.01132e-12),
    15: (-0.458147, -1.97178e-05, 3.87206e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (69.953, 1.8, 2.0033),  # 1
        (38.458, 5.4, 1.696797),
        (240.106, 0.2, None),
        (42.228, 4.0, 1.603112),
        (213.904, d5, None),  # 5
        (65.018, 1.1, 1.772499),
        (9.57, 4.51, None),
        (-92.182, 0.9, 1.712995),
        (20.596, 1.41, None),
        (34.712, 3.3, 1.84666),  # 10
        (-24.754, 0.42, None),
        (-16.223, 0.8, 1.882997),
        (-52.307, d13, None),
        (0.0, 0.8, None),
        (10.752, 4.0, 1.7433),  # 15
        (-1517.334, 4.0, 1.647689),
        (9.583, 1.43, None),
        (67.785, 0.8, 1.60342),
        (10.688, 4.6, 1.496999),
        (-26.644, 2.0, None),  # 20
        (18.138, 3.0, 1.43387),
        (-148.961, d22, None),
        (23.486, 2.8, 1.772499),
        (-61.733, 0.9, 1.84666),
        (160.586, 2.0, None),  # 25
        (0.0, 2.4, 1.51633),
        (0.0, d27, None),  # 27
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
print(json.dumps(out))
