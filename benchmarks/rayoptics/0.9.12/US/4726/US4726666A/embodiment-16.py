"""Zoom lens for a 35 mm camera, 10 elements, 28.92 to 68 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (39.0, 37.15),
    2: (16.0, 48.52),
    3: (1.0, 65.95),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    17: (1.75422, -4.52256e-06, -2.95369e-07, -3.12816e-09, 8.71477e-10, 3.07059e-10, 8.91919e-11, 1.5964e-11, 8.34477e-13, -5.83606e-13),
    18: (-1.20752, 5.19195e-06, 2.21185e-07, -2.2531e-08, -9.73761e-10, 6.19352e-10, 1.42268e-10, 1.44367e-11, -3.00474e-13, -4.29547e-13),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (67.457, 4.3, 1.62299),  # 1
        (270.213, 0.2, None),
        (109.605, 1.8, 1.834),
        (23.5, 6.9, None),
        (460.0, 1.4, 1.713),  # 5
        (37.284, 4.5, None),
        (35.574, 4.1, 1.80518),
        (110.398, d8, None),
        (31.069, 3.5, 1.65844),
        (513.594, 2.3, None),  # 10
        (27.901, 3.5, 1.61272),
        (46.978, 0.2, None),
        (21.213, 3.5, 1.61272),
        (44.618, 1.2, None),
        (205.468, 4.8, 1.84666),  # 15
        (15.477, 3.0, None),
        (-810.657, 1.5, 1.834),
        (75.063, 0.2, None),
        (31.561, 3.5, 1.60342),
        (-38.24, d20, None),  # 20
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
