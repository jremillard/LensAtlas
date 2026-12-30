"""Zoom lens, 8 elements, 4.51243 to 12.89908 mm, f/2.5234 to 4.5401. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (13.45457, 1.62026, 1.2),
    2: (4.7596, 8.97143, 0.6),
    3: (1.5, 15.03122, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00056426, -1.8014e-05, 7.85e-07),
    8: (0.0, -0.00077896, 5.8597e-06, -1.6485e-06),
    15: (0.0, -0.00035866, 2.0215e-05, -6.7754e-07),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (24.1351, 0.7, 1.7725),  # 1
        (5.9538, 2.1, None),
        (-147.9609, 1.1, 1.52542),
        (74.8539, 0.2, None),
        (11.5684, 1.6, 1.84666),  # 5
        (20.812, d6, None),
        (0.0, 1.2, None),
        (6.3335, 1.7, 1.8061),
        (-20.9376, 0.2, None),
        (14.9502, 1.5, 1.7725),  # 10
        (-40.4131, 0.6, 1.84666),
        (4.4044, d12, None),
        (-27.9946, 1.5, 1.48749),
        (-11.0236, d14, None),
        (7.2319, 1.5, 1.58913),  # 15
        (50.0, 0.5, None),
        (0.0, 1.6, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2055, None),  # 20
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
