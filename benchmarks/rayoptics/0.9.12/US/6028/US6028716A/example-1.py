"""Zoom lens, 9 elements, 28.84 to 101.45 mm, f/3.5 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13, d16
    1: (9.0, 1.0, 2.27, 14.06, 7.401927),
    2: (14.18, 6.08, 4.78, 4.2, 33.763897),
    3: (0.8, 8.04, 9.15, 0.95, 67.97365),
}

ASPHERES = {  # surface: K, A4, A6
    9: (5.081, 2.434e-06, 6.462e-07),
    13: (-2.521, -5.677e-05, 1.319e-07),
    14: (0.4719, 2.78e-05, 8.034e-08),
}  # fmt: skip


def rows(d4, d7, d11, d13, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-129.95, 1.3, 1.48749),  # 1
        (29.51, 1.99, None),
        (29.12, 2.2, 1.84666),
        (39.39, d4, None),
        (14.0, 1.1, 1.84666),  # 5
        (11.92, 3.0, 1.48749),
        (-234.68, d7, None),
        (0.0, 2.5, None),
        (-19.7, 1.5, 1.6932),
        (-21.42, 2.0, 1.84666),  # 10
        (-62.22, d11, None),
        (25202.75, 4.1, 1.7725),
        (-15.62, d13, None),
        (-18.26, 1.5, 1.6968),
        (73.66, 2.3, 1.84666),  # 15
        (218.48, d16, None),  # 16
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
