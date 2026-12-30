"""Zoom lens for a small sensor, 9 elements, 1 to 2.83737 mm, f/2.07 to 3.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (2.64248, 0.31278, 0.306),
    2: (1.54004, 0.89799, 0.306),
    3: (0.36408, 2.6692, 0.306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.201885, -0.575443, 1.44367, -1.43251),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (3.3344, 0.1578, 1.804),  # 1
        (1.199, 0.3398, None),
        (-3.8574, 0.1335, 1.6779),
        (2.5779, 0.085, None),
        (2.1254, 0.3155, 1.84666),  # 5
        (11.1743, d6, None),
        (0.0, 0.1214, None),
        (3.1547, 0.3155, 1.804),
        (-6.3777, 0.0243, None),
        (1.7098, 0.4794, 1.6393),  # 10
        (-2.065, 0.8495, 1.7847),
        (1.1352, 0.1153, None),
        (3.6297, 0.2366, 1.48749),
        (-111.3138, 0.4794, None),
        (2.4154, 0.2609, 1.804),  # 15
        (20.2529, d16, None),
        (14.4541, 0.3034, 1.60602),
        (-4.2949, 0.1214, None),
        (0.0, 0.4053, 1.5168),
        (0.0, d20, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
