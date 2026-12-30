"""Zoom lens, 12 elements, 5.43 to 21.15 mm, f/3.51 to 6.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.27  # no value depends on it

POSITIONS = {  # d8, d13, d14, d16, d21, d23
    1: (0.3, 3.53, 2.0, 5.33, 4.74, 1.5),
    2: (3.32, 1.21, 0.89, 1.63, 8.36, 2.0),
    3: (5.18, 0.6, 0.4, 0.3, 7.92, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 8.26967e-05, 0.0, 0.0),
    15: (0.0, -0.000595864, -1.6112e-06, 0.0),
    19: (0.0, -0.000287785, -4.24082e-05, -6.46386e-06),
    21: (0.0, 0.00175984, 5.35614e-05, -1.3556e-05),
}  # fmt: skip


def rows(d8, d13, d14, d16, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (220.658, 0.5, 1.63493),  # 1
        (12.198, 1.9, None),
        (0.0, 7.8, 1.816),
        (0.0, 0.1, None),
        (37.263, 1.24, 1.497),  # 5
        (-17.82, 0.1, None),
        (9.132, 1.36, 1.52542),
        (-151.105, d8, None),
        (-133.261, 0.3, 1.883),
        (6.357, 0.85, None),  # 10
        (-14.627, 0.5, 1.7725),
        (5.667, 0.97, 1.92286),
        (19.219, d13, None),
        (0.0, d14, None),
        (7.141, 0.99, 1.52542),  # 15
        (84.808, d16, None),
        (6.271, 1.86, 1.497),
        (-16.417, 0.3, None),
        (6.041, 1.37, 1.52542),
        (0.0, 0.5, 1.63493),  # 20
        (4.51, d21, None),
        (-10.0, 0.5, 1.52542),
        (483.582, d23, None),
        (30.0, 1.44, 1.52542),
        (-15.0, 0.36, None),  # 25
        (0.0, 1.55, 1.51633),
        (0.0, 0.34, None),  # 27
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
