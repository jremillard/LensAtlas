"""Zoom lens, 9 elements, 1 to 3 mm, f/2.77 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d19
    1: (2.48, 0.64, 0.67, 0.194179),
    2: (0.85, 2.19, 0.44, 0.203852),
    3: (0.37, 2.99, 0.53, 0.21095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.137419, -0.193961, -0.335111, -0.188952, -3.10932),
}  # fmt: skip


def rows(d8, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (4.174, 0.34, 1.696797),  # 1
        (-27.819, 0.03, None),
        (2.44, 0.12, 1.712995),
        (1.45, 0.41, None),
        (-3.954, 0.12, 1.743997),  # 5
        (1.198, 0.22, None),
        (1.39, 0.27, 1.84666),
        (2.677, d8, None),
        (0.0, 0.1, None),
        (0.69, 0.31, 1.7433),  # 10
        (1.62, 0.07, 1.805181),
        (0.634, 0.12, None),
        (2.777, 0.21, 1.772499),
        (-3.05, d14, None),
        (8.577, 0.07, 1.761821),  # 15
        (2.619, 0.25, 1.719995),
        (-4.376, d17, None),
        (0.0, 0.45, 1.51633),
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
