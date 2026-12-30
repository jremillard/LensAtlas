"""Zoom lens, 12 elements, 24.727 to 101.908 mm, f/3.61 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d22
    1: (56.6702, 2.5, 16.2, 38.001503),
    2: (18.6, 7.496, 7.9, 57.333285),
    3: (2.0, 8.6983, 2.0, 107.590281),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.523e-06, 3.865e-09, -7.973e-12, 1.805e-14),
    20: (0.0, -9.256e-06, -5.305e-09, -1.131e-10, 3.622e-13),
}  # fmt: skip


def rows(d6, d13, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (134.0814, 2.0, 1.80411),  # 1
        (26.803, 9.6, None),
        (-408.8541, 2.0, 1.48749),
        (45.051, 0.4, None),
        (37.6455, 4.4, 1.86074),  # 5
        (70.4556, d6, None),
        (79.5627, 2.4, 1.48749),
        (-15685.195, 0.1, None),
        (72.059, 3.9, 1.48749),
        (-72.059, 0.1, None),  # 10
        (26.6245, 5.7, 1.48749),
        (-68.6946, 1.1, 1.86074),
        (648.6916, d13, None),
        (0.0, 1.5, None),
        (-133.8865, 2.9, 1.86074),  # 15
        (-29.4116, 1.0, 1.58144),
        (70.394, 1.3, None),
        (-100.1752, 1.1, 1.80454),
        (100.1754, d19, None),
        (137.3857, 1.2, 1.86074),  # 20
        (55.6664, 4.0, 1.6228),
        (-55.6663, d22, None),  # 22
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
