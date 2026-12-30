"""Zoom lens, 19 elements, 1 to 4.7 mm, f/1.66 to 2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.05  # no value depends on it

POSITIONS = {  # d13, d21, d28, d33, d39
    1: (0.29, 11.29, 0.75, 0.78, 0.293324),
    2: (7.69, 3.9, 0.25, 1.28, 0.292201),
    3: (9.09, 2.49, 0.29, 1.24, 0.291285),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0636477, -0.000539706, 5.8656e-05, 0.0),
    25: (-46.7145, 0.000113187, 8.62692e-05, -4.62136e-06),
}  # fmt: skip


def rows(d13, d21, d28, d33, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (100.213, 0.93, 1.712995),  # 1
        (11.631, 4.58, None),
        (-38.83, 0.84, 1.719995),
        (24.269, 2.11, None),
        (-34222.16, 2.33, 1.84666),  # 5
        (-19.876, 5.64, None),
        (22.37, 2.8, 1.563839),
        (-22.37, 0.39, None),
        (26.314, 0.58, 1.84666),
        (8.291, 2.37, 1.518229),  # 10
        (43.63, 0.06, None),
        (9.495, 1.6, 1.517417),
        (54.537, d13, None),
        (7.817, 0.29, 1.882997),
        (2.724, 1.23, None),  # 15
        (-12.708, 1.19, 1.808095),
        (-4.264, 0.5, 1.8596),
        (7.038, 0.47, None),
        (5.999, 1.14, 1.60342),
        (-5.999, 0.2, 1.882997),  # 20
        (-10.274, d21, None),
        (0.0, 1.02, None),
        (-6.566, 0.23, 1.638539),
        (9.486, 1.14, 1.688931),
        (-17.487, 2.22, None),  # 25
        (158.312, 1.6, 1.548141),
        (-4.6, 0.29, 2.0033),
        (-6.538, d28, None),
        (46.927, 0.82, 1.638539),
        (-11.673, 0.06, None),  # 30
        (8.348, 0.29, 1.92286),
        (5.556, 1.49, 1.43387),
        (-17.557, d33, None),
        (0.0, 0.84, 1.48749),
        (0.0, 0.26, 1.647689),  # 35
        (0.0, 1.75, None),
        (0.0, 5.83, 1.58913),
        (0.0, 1.09, 1.51633),
        (0.0, d39, None),  # 39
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
