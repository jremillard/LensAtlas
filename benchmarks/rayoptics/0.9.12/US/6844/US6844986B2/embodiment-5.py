"""Zoom lens, 9 elements, 1 to 3 mm, f/2.74 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d19
    1: (2.88, 0.76, 0.63, 0.210691),
    2: (1.16, 2.18, 0.45, 0.203524),
    3: (0.44, 3.26, 0.61, 0.204976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.119329, -0.110868, -0.153042, 0.0164718, -0.983342),
}  # fmt: skip


def rows(d8, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (4.93, 0.44, 1.603112),  # 1
        (-52.251, 0.04, None),
        (4.31, 0.15, 1.712995),
        (1.641, 0.5, None),
        (-7.359, 0.15, 1.743997),  # 5
        (1.494, 0.31, None),
        (1.793, 0.33, 1.84666),
        (3.652, d8, None),
        (0.0, 0.13, None),
        (0.792, 0.4, 1.8061),  # 10
        (2.392, 0.09, 1.84666),
        (0.673, 0.16, None),
        (2.182, 0.25, 1.804),
        (-5.89, d14, None),
        (14.95, 0.3, 1.772499),  # 15
        (-2.034, 0.09, 1.84666),
        (-4.27, d17, None),
        (0.0, 0.55, 1.51633),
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
