"""Zoom lens, 7 elements, 7.72 to 25.5 mm, f/2.89 to 5.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (18.8461, 6.1501, 0.998569),
    2: (7.9006, 12.8069, 0.998468),
    3: (1.8325, 24.9968, 0.998316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2152, -0.00022326, -4.8222e-06, 4.4956e-08, -4.4353e-09),
    8: (-1.7578, -0.00018167, -8.7529e-06, -3.202e-08, -5.1852e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (200.0, 1.3, 1.7725),  # 1
        (6.0701, 2.0, None),
        (10.3134, 2.2, 1.79504),
        (32.0656, d4, None),
        (0.0, 0.4, None),  # 5
        (7.1381, 2.2, 1.49782),
        (-72.5371, 0.1, None),
        (10.8934, 2.6, 1.6935),
        (-6.8548, 0.8, 1.654115),
        (5.3379, 0.95, None),  # 10
        (1831.2738, 1.3, 1.49782),
        (-25.0522, d12, None),
        (31.9868, 1.95, 1.51633),
        (-31.9868, 3.8, None),
        (0.0, 2.0, 1.54437),  # 15
        (0.0, d16, None),  # 16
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
