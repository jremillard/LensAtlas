"""Zoom lens, 10 elements, 4.3 to 42.4 mm, f/3.6 to 5.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21
    1: (0.8, 14.16, 5.21, 4.6),
    2: (1.0, 8.71, 6.46, 6.14),
    3: (3.45, 6.42, 8.45, 6.84),
    4: (14.45, 2.66, 8.82, 8.87),
    5: (20.42, 0.68, 12.9, 5.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0, 0.0, 9.71865e-09, -1.78827e-10),
    7: (-2.0037, 0.0020666, -1.13015e-05, 8.35449e-07, 0.0),
    13: (-6.73213, 0.00105442, -5.4041e-05, 2.742e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (38.793, 0.85, 1.92286),  # 1
        (25.237, 2.8, 1.6968),
        (189.882, 0.2, None),
        (24.986, 1.9, 1.7725),
        (58.352, d5, None),  # 5
        (-61426.222, 0.85, 1.84862),
        (4.62, 2.91, None),
        (-19.907, 0.55, 1.713),
        (25.51, 0.2, None),
        (12.054, 1.15, 1.94595),  # 10
        (108.693, d11, None),
        (0.0, -0.2, None),
        (8.253, 1.2, 1.76753),
        (-34.623, 2.1, None),
        (24.644, 0.5, 1.94595),  # 15
        (7.483, 0.58, None),
        (-87.667, 0.95, 1.497),
        (-8.052, -0.1, None),
        (0.0, d19, None),
        (11.25, 1.75, 1.48749),  # 20
        (-168.108, d21, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.5, None),  # 23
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
