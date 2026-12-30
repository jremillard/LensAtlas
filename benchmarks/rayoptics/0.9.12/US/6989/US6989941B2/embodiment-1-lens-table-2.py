"""Zoom lens, 8 elements, 2.95 to 7.95 mm, f/0.96 to 1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (11.93, 8.0, 1.0, 4.06531),
    2: (1.84, 0.71, 8.3, 4.061496),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (-0.1563706, 0.0004728209, -0.0007156535, 0.0001447493, -8.318544e-06, -1.591019e-06, -6.372899e-08, 5.90886e-08, -4.137393e-09),
    10: (1.143404, 0.0005749652, -0.0002671578, 0.000124133, 1.22451e-05, -8.496123e-06, 1.101385e-06, -3.958868e-08, -6.643363e-10),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (24.71, 0.8, 1.816),  # 1
        (8.753, 0.681, None),
        (11.201, 0.7, 1.804),
        (6.077, 3.59, None),
        (-11.687, 1.903, 1.62004),  # 5
        (10.444, 2.565, 1.84666),
        (-60.21, d7, None),
        (0.0, d8, None),
        (9.003, 5.857, 1.497),
        (-16.549, 0.1, None),  # 10
        (21.845, 2.711, 1.58913),
        (-76.561, 0.1, None),
        (66.787, 0.8, 1.84666),
        (8.383, 0.882, None),
        (12.603, 3.677, 1.62041),  # 15
        (-18.091, d16, None),
        (0.0, 4.0, 1.51633),
        (0.0, d18, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
