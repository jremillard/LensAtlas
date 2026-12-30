"""Zoom lens for digital cameras, 10 elements, 7.107 to 19.981 mm, f/2.06 to 2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d7, d13, d18, d20
    1: (0.77, 38.42, 1.87, 0.7, 1.0),
    2: (24.92, 13.67, 2.21, 1.58, 1.0),
    3: (36.37, 1.93, 2.13, 2.14, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -6.61131e-05, 9.06473e-07, -1.17562e-07, 2.92652e-09),
    17: (0.0, -0.000151625, 6.69952e-06, -8.83129e-08, 0.0),
}  # fmt: skip


def rows(d2, d7, d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (48.47, 7.48, 1.48749),  # 1
        (336.818, d2, None),
        (57.531, 1.2, 1.84666),
        (16.239, 8.63, None),
        (-38.244, 1.18, 1.48749),  # 5
        (21.265, 4.53, 1.84666),
        (224.764, d7, None),
        (0.0, 1.94, None),
        (44.973, 1.54, 1.58913),
        (-39.732, 0.1, None),  # 10
        (6.394, 1.54, 1.7725),
        (8.307, 1.11, 1.84666),
        (5.01, d13, None),
        (7.445, 3.26, 1.7725),
        (-14.514, 1.78, 1.62004),  # 15
        (5.146, 3.34, None),
        (8.689, 2.98, 1.48749),
        (-30.459, d18, None),
        (0.0, 3.5, 1.51633),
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
