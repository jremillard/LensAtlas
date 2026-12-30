"""Zoom lens, 8 elements, 5 to 14.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (14.64, 4.83, 3.55, 0.918092),
    2: (5.46, 13.24, 3.02, 0.924306),
    3: (2.12, 21.64, 2.51, 0.910392),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.242523, -0.000597797, -1.56333e-06, -7.09941e-07, 2.27735e-08, -6.39051e-10),
    8: (-0.127422, -0.000312555, -9.46539e-06, 8.23854e-08, -3.89693e-08, 0.0),
    14: (0.0, -0.000172597, 7.00489e-06, -1.67824e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (59.735, 1.3, 1.6747),  # 1
        (6.518, 2.02, None),
        (21.785, 0.8, 1.7725),
        (8.687, 1.48, None),
        (11.006, 2.0, 1.84666),  # 5
        (33.156, d6, None),
        (0.0, 0.8, None),
        (4.526, 2.2, 1.7433),
        (11.087, 0.6, 1.69895),
        (3.873, 0.75, None),  # 10
        (10.369, 0.5, 1.84666),
        (6.401, 1.8, 1.60311),
        (-19.975, d13, None),
        (12.11, 1.5, 1.48749),
        (-54.317, d15, None),  # 15
        (0.0, 2.83, 1.51633),
        (0.0, d17, None),  # 17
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
