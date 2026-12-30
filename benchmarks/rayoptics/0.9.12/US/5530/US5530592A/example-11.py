"""Zoom lens, 11 elements, 1 to 12.65 mm, f/1.8 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d25
    1: (0.24, 6.38, 2.37, 0.736218),
    2: (3.87, 1.96, 2.31, 1.5781),
    3: (6.29, 0.33, 2.37, 0.745379),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.2612, -0.002388, 0.0002364, -6.451e-05, -3.051e-05),
}  # fmt: skip


def rows(d6, d12, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (36.928, 0.391, 1.80518),  # 1
        (8.368, 0.312, None),
        (11.877, 1.13, 1.6968),
        (-36.615, 0.043, None),
        (6.411, 1.195, 1.6968),  # 5
        (66.685, d6, None),
        (9.469, 0.173, 1.883),
        (1.788, 0.82, None),
        (-3.019, 0.152, 1.6968),
        (3.123, 0.217, None),  # 10
        (3.695, 0.5, 1.84666),
        (-14.962, d12, None),
        (0.0, 1.413, None),
        (5.247, 0.652, 1.60342),
        (17.26, d15, None),  # 15
        (-13.719, 0.434, 1.51633),
        (-5.243, 0.032, None),
        (7.556, 0.195, 1.80518),
        (2.779, 0.869, 1.48749),
        (-23.427, 0.032, None),  # 20
        (3.644, 0.434, 1.48749),
        (-16.329, 0.869, None),
        (0.0, 0.543, 1.51633),
        (0.0, 3.26, 1.60342),
        (0.0, d25, None),  # 25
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
