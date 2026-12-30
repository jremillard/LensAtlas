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
    1: (2.96, 0.54, 0.7, 0.0113025),
    2: (1.49, 1.95, 0.26, -0.001970785),
    3: (0.28, 3.18, 0.31, -0.001575279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0250462, 0.0163662, -0.0106286, 0.00652447),
    8: (0.0, -0.0741926, -0.0323268, -0.150837, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (7.848, 0.17, 1.7725),  # 1
        (1.894, 0.08, None),
        (2.942, 0.22, 1.8061),
        (1.25, 0.34, None),
        (1.735, 0.35, 1.84666),  # 5
        (3.718, d6, None),
        (0.0, 0.14, None),
        (0.881, 0.39, 1.8061),
        (3.976, 0.14, 1.84666),
        (0.784, 0.14, None),  # 10
        (3.751, 0.27, 1.72916),
        (-2.716, d12, None),
        (3.953, 0.32, 1.48749),
        (-5.192, d14, None),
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
