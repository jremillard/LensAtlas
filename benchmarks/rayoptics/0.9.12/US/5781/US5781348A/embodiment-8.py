"""Zoom lens, 13 elements, 38.9916 to 184.2739 mm, f/3.96 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1456, 5.0942, 2.4786, 17.6699, 8.2242),
    2: (13.1825, 3.4256, 4.1472, 10.7902, 25.6272),
    3: (23.1413, 2.2828, 5.29, 5.7074, 48.2883),
    4: (29.6264, 1.8932, 5.6796, 1.8932, 75.6604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.6928, -2.19013e-05, -9.86635e-09, -2.20304e-09, 2.30576e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (64.8786, 4.039, 1.48749),  # 1
        (-44.0268, 1.389, 1.84666),
        (-71.2983, d3, None),
        (-47.9671, 1.01, 1.835),
        (23.321, 1.01, None),  # 5
        (18.5288, 2.903, 1.80518),
        (-82.6139, 0.694, None),
        (-22.7213, 1.01, 1.835),
        (134.9364, d9, None),
        (1262.136, 2.146, 1.5168),  # 10
        (-20.0833, d11, None),
        (0.0, 2.272, None),
        (-40.8344, 1.262, 1.58518),
        (-63.1068, 0.884, None),
        (29.3204, 3.155, 1.48749),  # 15
        (-14.5314, 1.01, 1.84666),
        (-23.7048, 1.767, None),
        (-34.812, 1.641, 1.49108),
        (-26.1669, d19, None),
        (-92.0506, 3.282, 1.84666),  # 20
        (-24.0797, 0.126, None),
        (-51.8483, 1.262, 1.835),
        (527.5741, 5.049, None),
        (-14.9064, 1.515, 1.835),
        (-125.8215, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
