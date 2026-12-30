"""Zoom lens, 11 elements, 1 to 9.76 mm, f/1.85 to 2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22
    1: (0.15, 2.74, 1.64, 0.190761),
    2: (2.13, 0.75, 0.81, 1.020071),
    3: (2.69, 0.19, 1.63, 0.198947),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-3.24, 0.06578, -0.01729, -0.0008774, 0.001601),
    15: (0.1204, -0.002688, 0.01003, -0.02891, 0.0),
    18: (-3.069, 0.02134, -0.004773, 0.01123, -0.004209),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (13.534, 0.18, 1.84666),  # 1
        (4.112, 1.21, 1.71299),
        (-16.831, 0.04, None),
        (3.173, 0.6, 1.77249),
        (6.78, d5, None),  # 5
        (4.37, 0.14, 1.8348),
        (1.013, 0.57, None),
        (-1.234, 0.12, 1.69679),
        (1.525, 0.44, 1.84666),
        (-11.259, d10, None),  # 10
        (0.0, 0.33, None),
        (1.649, 0.76, 1.6779),
        (-13.084, 0.04, None),
        (2.28, 0.14, 1.84666),
        (1.243, 0.18, None),  # 15
        (2.016, 0.4, 1.58312),
        (4.117, d17, None),
        (2.391, 0.64, 1.58913),
        (-1.763, 0.12, 1.84666),
        (-3.732, 0.6, None),  # 20
        (0.0, 0.88, 1.51633),
        (0.0, d22, None),  # 22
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
