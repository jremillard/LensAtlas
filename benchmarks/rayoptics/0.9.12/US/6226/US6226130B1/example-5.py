"""Zoom lens, 12 elements, 1 to 16.08 mm, f/1.65 to 2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d29
    1: (0.16, 7.06, 3.63, 0.272837),
    2: (5.42, 1.81, 2.63, 1.270293),
    3: (6.9, 0.33, 3.67, 0.225772),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (21.8527, -0.00625263, -0.000188327, -1.78777e-05),
    19: (0.643103, -0.00414656, 5.29237e-05, -2.13505e-05),
}  # fmt: skip


def rows(d5, d13, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (13.491, 0.3, 1.84666),  # 1
        (7.108, 1.01, 1.603112),
        (-156.379, 0.04, None),
        (6.721, 0.58, 1.696797),
        (18.681, d5, None),  # 5
        (8.425, 0.16, 1.834807),
        (1.508, 0.67, None),
        (-5.965, 0.14, 1.834807),
        (7.802, 0.11, None),
        (3.066, 0.55, 1.84666),  # 10
        (-7.878, 0.05, None),
        (-4.92, 0.14, 1.772499),
        (12.676, d13, None),
        (0.0, 0.67, None),
        (-3.452, 0.18, 1.696797),  # 15
        (-16.552, 0.28, None),
        (11.329, 0.81, 1.583126),
        (-3.55, d18, None),
        (4.725, 0.65, 1.583126),
        (-34.15, 0.3, None),  # 20
        (13.584, 0.18, 1.84666),
        (3.861, 0.78, 1.48749),
        (-5.18, 0.35, None),
        (0.0, 0.35, 1.51633),
        (0.0, 0.71, None),  # 25
        (0.0, 0.24, 1.55),
        (0.0, 3.54, 1.58913),
        (0.0, 0.42, 1.52),
        (0.0, d29, None),  # 29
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
