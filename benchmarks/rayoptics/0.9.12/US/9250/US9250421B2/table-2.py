"""Zoom lens, 19 elements, 16.5 to 48.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.83  # no value depends on it

POSITIONS = {  # d5, d13, d19, d25, d28, d31, d34
    1: (1.21, 19.85, 0.5, 5.05, 2.31, 6.13, 17.7),
    2: (14.13, 7.41, 3.4, 2.15, 1.67, 6.77, 27.71),
    3: (28.04, 1.55, 4.1, 1.46, 1.52, 6.92, 35.21),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.4457e-05, -2.6643e-08, 0.0),
    15: (0.0, -1.6141e-05, -3.0208e-08, 0.0),
    26: (0.0, -3.6495e-05, -2.4544e-08, 9.5727e-11),
    34: (0.0, -3.3573e-06, -2.3728e-08, 5.6692e-11),
}  # fmt: skip


def rows(d5, d13, d19, d25, d28, d31, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (255.8468, 2.0, 1.8467),  # 1
        (78.1198, 6.03, 1.7292),
        (675.0, 0.15, None),
        (48.5342, 6.0, 1.7725),
        (121.3923, d5, None),  # 5
        (100.3003, 1.9, 1.8047),
        (13.1814, 7.7, None),
        (-23.9577, 1.2, 1.881),
        (100.7248, 1.06, None),
        (49.0696, 5.91, 1.8052),  # 10
        (-21.1405, 0.6, None),
        (-18.1774, 1.92, 1.8348),
        (-40.0354, d13, None),
        (0.0, 0.5, None),
        (42.2909, 4.0, 1.5154),  # 15
        (-40.792, 1.2, 1.8467),
        (-516.5281, 0.15, None),
        (56.116, 5.16, 1.6516),
        (-30.337, d19, None),
        (-81.5934, 1.0, 1.6968),  # 20
        (27.0733, 0.4, None),
        (23.9653, 1.97, 1.8467),
        (36.8105, 0.5, None),
        (22.2231, 2.58, 1.4875),
        (42.5759, d25, None),  # 25
        (39.9239, 1.3, 1.6838),
        (18.5145, 8.1, 1.497),
        (-23.7564, d28, None),
        (191.4336, 1.74, 1.8052),
        (-68.157, 0.8, 1.7015),  # 30
        (21.8622, d31, None),
        (55.7168, 5.46, 1.497),
        (-23.0838, 1.3, 1.6838),
        (-59.6498, d34, None),
        (0.0, 2.0, 1.5168),  # 35
        (0.0, 1.0, None),  # 36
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
