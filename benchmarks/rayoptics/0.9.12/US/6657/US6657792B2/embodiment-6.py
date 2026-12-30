"""Zoom lens, 8 elements, 39 to 193.47 mm, f/5 to 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d15
    1: (2.5, 5.0, 14.75, 10.11),
    2: (14.48, 2.13, 6.37, 45.6),
    3: (17.45, 1.5, 3.3, 88.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 4.4473e-05, -9.3328e-08, 0.0),
    12: (0.0, 1.7693e-05, -2.4582e-07, 3.4384e-09),
    13: (0.0, -4.3961e-05, -1.4116e-07, 0.0),
}  # fmt: skip


def rows(d4, d7, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-36.273, 1.5, 1.84666),  # 1
        (-66.961, 0.1, None),
        (29.3, 3.0, 1.618),
        (-156.873, d4, None),
        (-28.092, 2.6, 1.883),  # 5
        (12.945, 2.3, 1.84666),
        (80.376, d7, None),
        (17.411, 1.0, 1.84666),
        (10.438, 6.0, 1.6968),
        (-28.163, 1.11, None),  # 10
        (0.0, d11, None),
        (-148.286, 2.9, 1.74077),
        (-35.297, 3.35, None),
        (-11.311, 1.5, 1.72916),
        (226.231, d15, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
