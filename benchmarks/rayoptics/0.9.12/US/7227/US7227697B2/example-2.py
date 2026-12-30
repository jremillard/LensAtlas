"""Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (4.84, 0.1, 0.81, 0.55351),
    2: (2.38, 0.15, 3.22, 0.481124),
    3: (0.21, 0.53, 5.01, 0.458852),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00419483, 0.000377619, -2.9191e-05),
    2: (0.0, 0.00132079, 0.000954364, 6.8833e-05),
    4: (-0.921, 0.0028189, -0.0017566, 0.0),
    5: (0.0, 0.0335772, -0.0114423, 0.00201674),
    7: (-0.725, -0.00431569, 0.0260664, -0.00478944),
    9: (-1.439, -0.000776886, -0.000677723, 3.26587e-05),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-6.192, 0.5, 1.497),  # 1
        (6.326, d2, None),
        (0.0, -0.01, None),
        (2.037, 1.14, 1.52542),
        (-3.175, d5, None),  # 5
        (25.28, 0.85, 1.60687),
        (1.808, d7, None),
        (-7.945, 0.98, 1.52542),
        (-3.406, 2.57, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
