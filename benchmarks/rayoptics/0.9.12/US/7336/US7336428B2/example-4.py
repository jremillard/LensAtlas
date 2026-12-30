"""Zoom lens, 8 elements, 4.46 to 18.274 mm, f/2.8 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (26.31, 5.71, 3.41),
    2: (10.64, 13.58, 2.53),
    3: (2.46, 26.94, 2.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.593, -5.21721e-05, 1.35472e-05, -1.60073e-07, 8.18893e-10),
    4: (-0.267, -0.000536622, 1.87785e-05, -2.34186e-07, 6.47476e-10),
    8: (-2.764, 3.65365e-05, 1.70796e-06, -1.47291e-07, 4.47653e-09),
    15: (31.103, -0.000588505, 5.86985e-06, -6.62903e-07, 3.27987e-09),
    16: (-3.969, -0.000653373, 9.42874e-05, -6.79301e-06, 1.91081e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (121.056, 1.43, 1.7725),  # 1
        (9.38, 2.15, None),
        (16.015, 1.44, 1.7433),
        (8.193, 2.98, None),
        (16.12, 2.94, 1.84666),  # 5
        (45.014, d6, None),
        (0.0, 0.47, None),
        (14.773, 1.86, 1.7433),
        (-994.295, 0.33, None),
        (13.147, 2.82, 1.7725),  # 10
        (72.079, 2.42, 1.84666),
        (8.13, 0.66, None),
        (29.342, 1.71, 1.48749),
        (-16.09, d14, None),
        (25.866, 2.62, 1.497),  # 15
        (-21.997, d16, None),
        (0.0, 0.76, 1.54771),
        (0.0, 0.44, None),
        (0.0, 0.4, 1.51633),
        (0.0, 0.6, None),  # 20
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
