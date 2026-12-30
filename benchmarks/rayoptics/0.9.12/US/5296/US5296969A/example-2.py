"""Zoom lens, 12 elements, 6.7 to 50.44 mm, f/1.85 to 2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d22
    1: (0.9, 16.837, 5.499, 4.379, 1.169344),
    2: (9.913, 7.824, 3.288, 6.59, 1.169523),
    3: (16.437, 1.3, 8.378, 1.5, 1.168805),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.1946, -0.00032421, -4.2221e-06, -3.3795e-09, -2.12e-09),
    16: (-0.0176, -0.00012306, -2.5845e-06, -7.5632e-08, 5.2398e-09),
}  # fmt: skip


def rows(d5, d10, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (31.49, 1.0, 1.84666),  # 1
        (19.7362, 4.4, 1.56873),
        (4430.218, 0.15, None),
        (22.7257, 3.0, 1.60311),
        (116.7742, d5, None),  # 5
        (115.6858, 0.7, 1.7725),
        (7.0383, 2.75, None),
        (-9.5163, 0.7, 1.48749),
        (10.6247, 1.95, 1.84666),
        (68.0601, d10, None),  # 10
        (0.0, 1.3, None),
        (6.4442, 5.0467, 1.58913),
        (-33.9443, 0.15, None),
        (13.6111, 0.7, 1.84666),
        (5.6389, d15, None),  # 15
        (9.1983, 2.6, 1.58913),
        (-109.4641, d17, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.6, 1.48749),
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
