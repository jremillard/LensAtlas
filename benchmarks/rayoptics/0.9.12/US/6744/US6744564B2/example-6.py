"""Zoom lens, 9 elements, 1 to 3 mm, f/2.55 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (2.94, 0.53, 0.72, -0.002217035),
    2: (1.48, 1.95, 0.25, 0.0003849942),
    3: (0.25, 3.16, 0.31, 0.009402256),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0292391, 0.0, 0.00235202, 0.00137638),
    8: (0.0, -0.0756772, -0.0516916, -0.105324, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (9.732, 0.17, 1.7725),  # 1
        (1.974, 0.09, None),
        (2.976, 0.22, 1.8061),
        (1.25, 0.33, None),
        (1.747, 0.36, 1.84666),  # 5
        (3.91, d6, None),
        (0.0, 0.14, None),
        (0.878, 0.39, 1.8061),
        (4.472, 0.14, 1.84666),
        (0.784, 0.14, None),  # 10
        (4.127, 0.26, 1.72916),
        (-2.569, d12, None),
        (4.461, 0.32, 1.48749),
        (-4.461, d14, None),
        (0.0, 0.25, 1.54771),  # 15
        (0.0, 0.14, None),
        (0.0, 0.14, 1.51633),
        (0.0, 0.17, None),
        (0.0, d19, None),  # 19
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
